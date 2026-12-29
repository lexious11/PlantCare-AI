"""Main entry point for the PlantCare AI Streamlit application."""
import streamlit as st
from PIL import UnidentifiedImageError
import torch

from components.ui import (
    configure_page,
    render_brand_and_hero,
    render_summary,
    render_upload_heading,
    render_disclaimer_and_footer,
)
from utils.constants import CONFIDENCE_THRESHOLD, MAX_IMAGES_PER_BATCH
from utils.disease_info import DISEASES
from utils.gradcam import grad_cam
from utils.leaf_gate import load_leaf_gate, looks_like_leaf
from utils.model import DEVICE, load_classifier
from utils.prediction import classify_image, format_class_name, read_uploaded_image


@st.cache_resource
def get_classifier():
    return load_classifier()


@st.cache_resource
def get_leaf_gate():
    return load_leaf_gate(DEVICE)


def show_disease_info(class_name, unsure):
    if class_name.endswith("___healthy"):
        if unsure:
            st.info(
                "The best guess is healthy, but the model is not sure, so this does not "
                "rule out disease. Check the plant yourself."
            )
            return
        st.success(
            "The model found no disease it knows. Keep monitoring the plant, water at "
            "the base and keep good airflow."
        )
        return
    info = DISEASES[class_name]
    if unsure:
        st.warning("This may be wrong. Check that the symptoms match before acting.")
    with st.expander("Symptoms and cause", expanded=unsure):
        st.markdown(f"**Symptoms:** {info['symptoms']}\n\n**Cause:** {info['cause']}")
    with st.expander("Treatment and prevention", expanded=not unsure):
        st.markdown(f"**Treatment:** {info['treatment']}\n\n**Prevention:** {info['prevention']}")
        links = " · ".join(f"[Source {i}]({url})" for i, url in enumerate(info["sources"], 1))
        st.caption(
            f"{links}. Sources are mostly from outside Indonesia. Ask a local agricultural "
            "officer which products are registered."
        )


def main():
    configure_page()
    render_brand_and_hero()

    try:
        model, class_names, inference_transform = get_classifier()
    except Exception as error:
        st.error("The model could not be loaded.")
        st.code(str(error))
        st.stop()

    gate = get_leaf_gate()
    if gate is None:
        st.warning("Leaf check is off: models/leaf_gate.pth was not found.")

    render_summary()
    render_upload_heading(MAX_IMAGES_PER_BATCH)

    with st.container(border=True):
        upload_tab, camera_tab = st.tabs(["Upload images", "Use camera"])
        with upload_tab:
            uploaded_files = st.file_uploader(
                "Choose leaf images",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                help=f"Select up to {MAX_IMAGES_PER_BATCH} images per classification batch.",
            )
        with camera_tab:
            use_camera = st.toggle("Turn on camera")
            photo = st.camera_input("Photograph one leaf") if use_camera else None
        uploaded_files = list(uploaded_files or [])
        if photo is not None:
            uploaded_files.insert(0, photo)

        unknown = "Automatic (default)"
        other = "Another plant (not listed)"
        plants = sorted({name.split("___")[0] for name in class_names})
        choices = {}  # file_id -> plant chosen for that photo
        skip_check = set()  # photos the user confirms are leaves

        valid_images = []
        if uploaded_files:
            if len(uploaded_files) > MAX_IMAGES_PER_BATCH:
                st.warning(
                    f"You selected {len(uploaded_files)} files. "
                    f"Only the first {MAX_IMAGES_PER_BATCH} will be used in this batch."
                )
                uploaded_files = uploaded_files[:MAX_IMAGES_PER_BATCH]

            for uploaded_file in uploaded_files:
                try:
                    image = read_uploaded_image(uploaded_file)
                    valid_images.append((uploaded_file.name, image, uploaded_file.file_id))
                except (UnidentifiedImageError, OSError, ValueError):
                    st.warning(f"Could not read {uploaded_file.name}. Please use a valid JPG or PNG image.")

            if valid_images:
                st.markdown(f"**{len(valid_images)} image(s) ready**")
                preview_cols = st.columns(min(3, len(valid_images)))
                for index, (filename, image, file_id) in enumerate(valid_images):
                    with preview_cols[index % len(preview_cols)]:
                        st.image(image, caption=filename, use_container_width=True)
                        with st.expander("Know the plant? (optional)"):
                            choice = st.selectbox(
                                "Plant in this photo",
                                [unknown, *plants, other],
                                format_func=format_class_name,
                                key=f"plant_{file_id}",
                                help="Choosing the plant limits the answer to that plant's categories.",
                            )
                            choices[file_id] = choice
                            if gate and st.checkbox("It is a leaf, skip the leaf check", key=f"leaf_{file_id}"):
                                skip_check.add(file_id)
                            categories = [n for n in class_names if n.split("___")[0] == choice]
                            if choice == other:
                                st.caption("⚠️ Not supported. This photo will be skipped.")
                            elif len(categories) == 1:
                                st.caption(
                                    "⚠️ Only one category for this plant: "
                                    f"{format_class_name(categories[0])}."
                                )

                supported = [item for item in valid_images if choices[item[2]] != other]
                if not supported:
                    st.error(
                        "These plants are not supported, so the model cannot diagnose them. "
                        "Please ask an agricultural expert."
                    )

                classify_clicked = st.button(
                    f"Classify {len(supported)} image(s)",
                    type="primary",
                    use_container_width=True,
                    disabled=not supported,
                )

                if classify_clicked:
                    st.markdown(
                        '<div class="section-heading">Classification results</div>',
                        unsafe_allow_html=True,
                    )
                    progress = st.progress(0)
                    status = st.empty()

                    for index, (filename, image, file_id) in enumerate(supported, start=1):
                        plant = choices[file_id] if choices[file_id] in plants else None
                        status.caption(
                            f"Analyzing image {index} of {len(supported)}: {filename}"
                        )
                        if (
                            gate
                            and file_id not in skip_check
                            and not looks_like_leaf(gate, inference_transform, image, DEVICE)
                        ):
                            st.error(
                                f"{filename}: this does not look like a plant leaf, so it was not "
                                "diagnosed. If it is a leaf, tick the skip option under the photo "
                                "and classify again."
                            )
                            progress.progress(index / len(supported))
                            continue

                        predictions = classify_image(
                            model, class_names, inference_transform, image, DEVICE, plant
                        )
                        best = predictions[0]
                        confidence = best["probability"]
                        predicted_label = format_class_name(best["label"])

                        unsure = confidence < CONFIDENCE_THRESHOLD
                        best_index = class_names.index(best["label"])
                        view, heatmap = grad_cam(
                            model, inference_transform, image, best_index, DEVICE
                        )

                        with st.container(border=True):
                            result_left, result_right = st.columns([1.6, 1])
                            with result_left:
                                title = "Best guess (not sure)" if unsure else "Predicted category"
                                st.markdown(
                                    f'<div class="result-title">{title}</div>'
                                    f'<div class="result-label">{predicted_label}</div>'
                                    '<div class="result-title">Model confidence</div>'
                                    f'<div class="confidence-number">{confidence * 100:.2f}%</div>',
                                    unsafe_allow_html=True,
                                )
                                st.progress(confidence)
                                if unsure:
                                    st.warning(
                                        "The model is not sure. Retake the photo with one leaf, "
                                        "good light and a plain background, or ask an expert."
                                    )
                                else:
                                    st.caption(
                                        "High confidence does not guarantee a correct result."
                                    )
                            with result_right:
                                st.image(image, caption=filename, use_container_width=True)

                            show_disease_info(best["label"], unsure)

                            with st.expander("Where did the model look? (Grad-CAM)"):
                                left, right = st.columns(2)
                                left.image(view, caption="Area the model sees", use_container_width=True)
                                right.image(heatmap, caption="Red = more influence", use_container_width=True)

                            with st.expander("View top predictions"):
                                for prediction in predictions:
                                    label = format_class_name(prediction["label"])
                                    score = prediction["probability"]
                                    st.write(f"**{label}** — {score * 100:.2f}%")
                                    st.progress(score)

                        progress.progress(index / len(supported))

                    status.success("All images have been processed.")

    render_disclaimer_and_footer()


if __name__ == "__main__":
    main()
