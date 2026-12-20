"""Main entry point for PlantCare AI."""
import streamlit as st

from components.classifier import render_classifier_tab
from components.dataset import render_dataset_tab
from components.ui import (
    configure_page,
    render_brand_and_hero,
    render_disclaimer_and_footer,
    render_summary,
)
from utils.model import DEVICE, load_classifier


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

    classifier_tab, dataset_tab = st.tabs(
        ["🌿 Classifier", "📊 Dataset & Preprocessing"]
    )

    with classifier_tab:
        render_classifier_tab(
            model=model,
            class_names=class_names,
            inference_transform=inference_transform,
            device=DEVICE,
        )

    with dataset_tab:
        render_dataset_tab(class_names)

    render_disclaimer_and_footer()


if __name__ == "__main__":
    main()
