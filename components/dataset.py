"""Dataset and preprocessing tab, populated from the checked K15 notebook."""
from collections import defaultdict

import streamlit as st

from utils.prediction import format_class_name


# Final split counts from the notebook after leaf-ID overlap filtering.
RAW_TOTAL_IMAGES = 54_305
RAW_TRAIN_MANIFEST = 43_596
RAW_TEST_MANIFEST = 10_709

PRE_CLEAN_TRAIN = 39_277
PRE_CLEAN_VALIDATION = 4_319

REMOVED_TRAIN_OVERLAP = 208
REMOVED_VALIDATION_OVERLAP = 24

FINAL_TRAIN = 39_069
FINAL_VALIDATION = 4_295
FINAL_TEST = 10_709
FINAL_TOTAL = FINAL_TRAIN + FINAL_VALIDATION + FINAL_TEST

TEST_METRICS = [
    {
        "Model": "Baseline CNN",
        "Test Accuracy": "97.64%",
        "Macro F1": "96.75%",
        "Weighted F1": "97.65%",
        "Test Loss": "0.0839",
    },
    {
        "Model": "ResNet18",
        "Test Accuracy": "98.64%",
        "Macro F1": "97.96%",
        "Weighted F1": "98.62%",
        "Test Loss": "0.0430",
    },
    {
        "Model": "ResNet18 + Augmentation",
        "Test Accuracy": "99.08%",
        "Macro F1": "98.77%",
        "Weighted F1": "99.08%",
        "Test Loss": "0.0269",
    },
]


def _render_split_bar(label, count, total):
    st.markdown(f"**{label}** · {count:,} images")
    st.progress(count / total)


def _group_classes(class_names):
    groups = defaultdict(list)
    for class_name in class_names:
        if "___" in class_name:
            plant, condition = class_name.split("___", 1)
        else:
            plant, condition = "Other", class_name
        groups[plant].append(condition)
    return dict(sorted(groups.items()))


def render_dataset_tab(class_names):
    st.markdown(
        '<div class="section-heading">Dataset overview</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-copy">A summary of the PlantVillage RGB dataset and the '
        'final leakage-checked split used in the K15 experiments.</div>',
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Original RGB images", f"{RAW_TOTAL_IMAGES:,}")
    c2.metric("Classification classes", "38")
    c3.metric("Plant groups", f"{len(_group_classes(class_names))}")

    st.markdown("#### Dataset source")
    st.write(
        "The project uses the **PlantVillage** color-image collection. "
        "The notebook obtains the RGB image archive from the "
        "**PlantVillage-Dataset GitHub repository**. The split and grouping "
        "metadata are downloaded separately from the **mohanty/PlantVillage "
        "dataset on Hugging Face**."
    )
    st.markdown(
        "**RGB image archive:** "
        "[spMohanty/PlantVillage-Dataset on GitHub]"
        "(https://github.com/spMohanty/PlantVillage-Dataset)  "
        "\n\n"
        "**Training/testing manifests and leaf mapping:** "
        "[mohanty/PlantVillage on Hugging Face]"
        "(https://huggingface.co/datasets/mohanty/PlantVillage)"
    )
    st.caption(
        "In the notebook, PlantVillage RGB images are downloaded from the GitHub "
        "archive, while color_train.txt, color_test.txt, and leaf-map.json are "
        "downloaded from Hugging Face. Therefore, the workflow uses both sources."
    )

    st.markdown("#### Final data split")
    st.write(
        "The original manifests contained 43,596 training images and 10,709 test images. "
        "A 10% group-based validation split was created from the training manifest. "
        "After removing samples whose derived leaf IDs overlapped with the held-out test "
        "groups, the final counts were:"
    )

    _render_split_bar("Training", FINAL_TRAIN, FINAL_TOTAL)
    _render_split_bar("Validation", FINAL_VALIDATION, FINAL_TOTAL)
    _render_split_bar("Testing", FINAL_TEST, FINAL_TOTAL)

    st.caption(
        f"Final usable split: {FINAL_TOTAL:,} images. "
        f"{RAW_TOTAL_IMAGES - FINAL_TOTAL:,} images were excluded during overlap cleaning."
    )

    st.markdown("#### Data leakage check")
    with st.container(border=True):
        st.markdown(
            "**Why was overlap cleaning needed?**\n\n"
            "The notebook grouped images using derived leaf IDs. The initial audit "
            "found 177 train–test shared leaf IDs and 19 validation–test shared leaf IDs. "
            "The workflow then removed 208 training images and 24 validation images "
            "associated with test-overlapping IDs."
        )
        st.success(
            "Final overlap check: 0 Train–Validation, 0 Train–Test, "
            "and 0 Validation–Test shared leaf IDs."
        )
        st.caption(
            "This zero-overlap result refers to the notebook's derived leaf-ID grouping "
            "check; it is not a guarantee that every possible near-duplicate image was detected."
        )

    st.markdown("#### Image quality inspection")
    q1, q2, q3 = st.columns(3)
    q1.metric("Inspection sample", "300 images")
    q2.metric("Image dimensions", "256 × 256")
    q3.metric("Corrupted in sample", "0")
    st.write(
        "A random sample of 300 training images was inspected in the notebook. "
        "All 300 sampled images were RGB and 256 × 256 pixels, with no corrupted "
        "images detected in that sample. This was a sample-based quality check, "
        "not a full re-scan of every image."
    )

    st.markdown("#### The 38 classification categories")
    st.write(
        "The class labels cover 14 plant groups. Expand a plant group to see "
        "the health and disease categories included in the model."
    )
    grouped = _group_classes(class_names)
    columns = st.columns(2)
    for index, (plant, conditions) in enumerate(grouped.items()):
        with columns[index % 2]:
            with st.expander(f"{plant.replace('_', ' ')} ({len(conditions)} classes)"):
                for condition in sorted(conditions):
                    st.write(f"• {format_class_name(condition)}")

    st.divider()
    st.markdown(
        '<div class="section-heading">Preprocessing pipeline</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-copy">The following steps describe the final '
        'ResNet18 + Data Augmentation experiment used by PlantCare AI.</div>',
        unsafe_allow_html=True,
    )

    steps = [
        (
            "1. Image loading and RGB conversion",
            "Each file is opened and converted to three-channel RGB before it is passed to the model.",
        ),
        (
            "2. Resize and center crop",
            "Images are resized to 256 pixels and center-cropped to 224 × 224 pixels using the ResNet18 evaluation transform.",
        ),
        (
            "3. Training-only data augmentation",
            "Training images may receive horizontal flip (p=0.5), vertical flip (p=0.5), random rotation (±15°), and ColorJitter (brightness 0.15, contrast 0.15, saturation 0.10).",
        ),
        (
            "4. Tensor conversion",
            "The image is converted into a PyTorch tensor with channel-first layout.",
        ),
        (
            "5. ImageNet normalization",
            "The RGB channels are normalized with mean (0.485, 0.456, 0.406) and standard deviation (0.229, 0.224, 0.225).",
        ),
        (
            "6. ResNet18 classification",
            "The processed 224 × 224 tensor is passed through the fine-tuned ResNet18 classifier, which produces scores for 38 classes.",
        ),
    ]

    for title, description in steps:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.write(description)

    st.info(
        "Random augmentation is applied only to the training split. "
        "Validation and test images use the deterministic ResNet18 evaluation transform."
    )

    st.markdown("#### Model training configuration")
    training_config = [
        {"Parameter": "Architecture", "Value": "ResNet18"},
        {"Parameter": "Initialization", "Value": "ImageNet pretrained weights"},
        {"Parameter": "Fine-tuning", "Value": "Full network fine-tuning; final layer replaced with 38 outputs"},
        {"Parameter": "Loss function", "Value": "CrossEntropyLoss"},
        {"Parameter": "Optimizer", "Value": "Adam"},
        {"Parameter": "Learning rate", "Value": "0.0001"},
        {"Parameter": "Batch size", "Value": "32"},
        {"Parameter": "Epochs", "Value": "10"},
    ]
    st.dataframe(training_config, hide_index=True, use_container_width=True)

    st.markdown("#### Final test-set comparison")
    st.write(
        "All three experiments were evaluated on the same held-out test split. "
        "The table below reproduces the results recorded in the project notebook."
    )
    st.dataframe(TEST_METRICS, hide_index=True, use_container_width=True)

    st.success(
        "Best result in this experiment: ResNet18 + Data Augmentation — "
        "99.08% test accuracy and 98.77% macro F1-score."
    )
    st.caption(
        "These results apply to the held-out PlantVillage test split. "
        "They should not be interpreted as guaranteed accuracy on photographs "
        "captured in uncontrolled field conditions."
    )
