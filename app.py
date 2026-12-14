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
from utils.constants import MAX_IMAGES_PER_BATCH
from utils.model import DEVICE, load_classifier
from utils.prediction import classify_image, format_class_name, read_uploaded_image


@st.cache_resource
def get_classifier():
    return load_classifier()


def main():
    configure_page()
    render_brand_and_hero()

    try:
        model, class_names, inference_transform = get_classifier()
    except Exception as error:
        st.error("The model could not be loaded.")
        st.code(str(error))
        st.stop()

    render_summary()
    render_upload_heading(MAX_IMAGES_PER_BATCH)

    with st.container(border=True):
        uploaded_files = st.file_uploader(
            "Choose leaf images",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            help=f"Select up to {MAX_IMAGES_PER_BATCH} images per classification batch.",
        )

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
                    valid_images.append((uploaded_file.name, image))
                except (UnidentifiedImageError, OSError, ValueError):
                    st.warning(f"Could not read {uploaded_file.name}. Please use a valid JPG or PNG image.")

            if valid_images:
                st.markdown(f"**{len(valid_images)} image(s) ready**")
                preview_cols = st.columns(min(3, len(valid_images)))
                for index, (filename, image) in enumerate(valid_images):
                    with preview_cols[index % len(preview_cols)]:
                        st.image(image, caption=filename, use_container_width=True)

                classify_clicked = st.button(
                    f"Classify {len(valid_images)} image(s)",
                    type="primary",
                    use_container_width=True,
                )

                if classify_clicked:
                    st.markdown(
                        '<div class="section-heading">Classification results</div>',
                        unsafe_allow_html=True,
                    )
                    progress = st.progress(0)
                    status = st.empty()

                    for index, (filename, image) in enumerate(valid_images, start=1):
                        status.caption(
                            f"Analyzing image {index} of {len(valid_images)}: {filename}"
                        )
                        predictions = classify_image(
                            model, class_names, inference_transform, image, DEVICE
                        )
                        best = predictions[0]
                        confidence = best["probability"]
                        predicted_label = format_class_name(best["label"])

                        with st.container(border=True):
                            result_left, result_right = st.columns([1.6, 1])
                            with result_left:
                                st.markdown(
                                    '<div class="result-title">Predicted category</div>'
                                    f'<div class="result-label">{predicted_label}</div>',
                                    unsafe_allow_html=True,
                                )
                                st.markdown(
                                    '<div class="result-title">Model confidence</div>'
                                    f'<div class="confidence-number">{confidence * 100:.2f}%</div>',
                                    unsafe_allow_html=True,
                                )
                                st.progress(confidence)
                                if "healthy" in best["label"].lower():
                                    st.caption(
                                        "The model classified this image as a healthy category."
                                    )
                                else:
                                    st.caption(
                                        "The model classified this image as the disease category shown above."
                                    )
                            with result_right:
                                st.image(image, caption=filename, use_container_width=True)

                            with st.expander("View top 5 predictions"):
                                for prediction in predictions:
                                    label = format_class_name(prediction["label"])
                                    score = prediction["probability"]
                                    st.write(f"**{label}** — {score * 100:.2f}%")
                                    st.progress(score)

                        progress.progress(index / len(valid_images))

                    status.success("All images have been classified.")

    render_disclaimer_and_footer()


if __name__ == "__main__":
    main()
