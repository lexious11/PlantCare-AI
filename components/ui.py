"""Presentation layer for the PlantCare AI Streamlit application."""
import streamlit as st


def configure_page():
    """Configure Streamlit and inject the custom PlantCare AI styling."""
    st.set_page_config(
        page_title="PlantCare AI | Plant Disease Classifier",
        page_icon="🌿",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        :root {
            --pc-green: #1F6B4A;
            --pc-green-dark: #164B36;
            --pc-green-soft: #EAF4ED;
            --pc-cream: #F7F8F2;
            --pc-ink: #1E2B24;
            --pc-muted: #68766E;
            --pc-border: #E2E9E2;
        }

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
            color: var(--pc-ink);
        }

        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(circle at 8% 0%, rgba(212, 235, 218, 0.55), transparent 27%),
                linear-gradient(180deg, #FAFCF8 0%, #F5F8F3 100%);
        }

        [data-testid="stHeader"] {
            background: rgba(250, 252, 248, 0.85);
        }

        .block-container {
            max-width: 1120px;
            /* Leave enough space below Streamlit's top toolbar. */
            padding-top: 4.5rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3 {
            font-family: 'Manrope', sans-serif !important;
            color: var(--pc-ink);
            letter-spacing: -0.035em;
        }

        .brand-row {
            display: flex;
            align-items: center;
            gap: 11px;
            margin-bottom: 1.5rem;
        }

        .brand-mark {
            width: 43px;
            height: 43px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 14px;
            background: var(--pc-green-soft);
            font-size: 24px;
        }

        .brand-name {
            font-family: 'Manrope', sans-serif;
            color: var(--pc-green-dark);
            font-size: 19px;
            line-height: 1.1;
            font-weight: 800;
        }

        .brand-caption {
            color: var(--pc-muted);
            font-size: 11px;
            margin-top: 3px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }

        .hero {
            background: linear-gradient(120deg, #174D37 0%, #23744F 62%, #39885B 100%);
            padding: 34px 36px;
            border-radius: 24px;
            color: white;
            margin: 0.4rem 0 1.25rem 0;
            box-shadow: 0 14px 35px rgba(27, 82, 56, 0.13);
        }

        .hero-kicker {
            color: #CBE6D2;
            font-size: 12px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.13em;
            margin-bottom: 10px;
        }

        .hero-title {
            color: white !important;
            font-family: 'Manrope', sans-serif;
            font-size: clamp(28px, 4vw, 43px);
            line-height: 1.12;
            font-weight: 800;
            letter-spacing: -0.045em;
            margin: 0 0 12px 0;
        }

        .hero-copy {
            max-width: 700px;
            color: #E4F1E7;
            line-height: 1.65;
            font-size: 15px;
            margin: 0;
        }

        .hero-pill {
            display: inline-block;
            margin-top: 19px;
            padding: 7px 12px;
            border: 1px solid rgba(255,255,255,0.28);
            border-radius: 999px;
            color: #F1F8F2;
            font-size: 12px;
            background: rgba(255,255,255,0.09);
        }

        .stat-card {
            border: 1px solid var(--pc-border);
            border-radius: 16px;
            background: rgba(255,255,255,0.88);
            padding: 16px 18px;
            min-height: 91px;
            box-shadow: 0 4px 15px rgba(35, 65, 45, 0.035);
        }

        .stat-label {
            color: var(--pc-muted);
            font-size: 12px;
            margin-bottom: 5px;
        }

        .stat-value {
            color: var(--pc-green-dark);
            font-family: 'Manrope', sans-serif;
            font-size: 21px;
            font-weight: 800;
        }

        .section-heading {
            font-family: 'Manrope', sans-serif;
            font-weight: 800;
            font-size: 22px;
            color: var(--pc-ink);
            letter-spacing: -0.03em;
            margin: 1.8rem 0 0.25rem 0;
        }

        .section-copy {
            color: var(--pc-muted);
            font-size: 13px;
            margin-bottom: 1rem;
        }

        .upload-panel {
            background: white;
            border: 1px solid var(--pc-border);
            border-radius: 18px;
            padding: 18px 20px 10px 20px;
            box-shadow: 0 5px 20px rgba(35, 65, 45, 0.035);
        }

        .result-title {
            color: var(--pc-muted);
            font-size: 11px;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            font-weight: 700;
            margin-bottom: 7px;
        }

        .result-label {
            font-family: 'Manrope', sans-serif;
            color: var(--pc-green-dark);
            font-size: 19px;
            line-height: 1.3;
            font-weight: 800;
            margin-bottom: 10px;
        }

        .confidence-number {
            color: var(--pc-green-dark);
            font-family: 'Manrope', sans-serif;
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.04em;
        }

        .small-muted {
            color: var(--pc-muted);
            font-size: 12px;
        }

        div.stButton > button[kind="primary"] {
            background: var(--pc-green) !important;
            border: 1px solid var(--pc-green) !important;
            border-radius: 12px !important;
            color: white !important;
            font-weight: 700 !important;
            min-height: 46px;
            transition: all 0.18s ease;
        }

        div.stButton > button[kind="primary"]:hover {
            background: var(--pc-green-dark) !important;
            border-color: var(--pc-green-dark) !important;
            transform: translateY(-1px);
        }

        [data-testid="stFileUploader"] {
            background: #FBFDFB;
            border: 1px dashed #A9C6B0;
            border-radius: 14px;
            padding: 10px;
        }

        [data-testid="stExpander"] {
            border: 1px solid var(--pc-border);
            border-radius: 14px;
            background: white;
        }

        .disclaimer {
            background: #F1F5EF;
            border-left: 4px solid #7BA887;
            color: #53645A;
            border-radius: 8px;
            padding: 12px 15px;
            font-size: 12px;
            line-height: 1.55;
            margin-top: 1.25rem;
        }

        .footer {
            border-top: 1px solid var(--pc-border);
            margin-top: 2.5rem;
            padding-top: 18px;
            text-align: center;
            color: var(--pc-muted);
            font-size: 11px;
        }

        @media (max-width: 700px) {
            .block-container {
                padding: 1rem 1rem 2rem 1rem;
            }
            .hero {
                padding: 25px 22px;
                border-radius: 18px;
            }
            .hero-copy {
                font-size: 14px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_brand_and_hero():
    st.markdown(
        """
        <div class="brand-row">
            <div class="brand-mark">🌿</div>
            <div>
                <div class="brand-name">PlantCare AI</div>
                <div class="brand-caption">Smart Plant Disease Detection</div>
            </div>
        </div>

        <div class="hero">
            <div class="hero-kicker">K15 · Deep Learning Project</div>
            <div class="hero-title">Understand your plant's health.</div>
            <p class="hero-copy">
                Upload a leaf image and let our image-classification model help
                identify its plant health category across 38 classes.
            </p>
            <span class="hero-pill">Powered by ResNet18 · Fine-tuned with field photos</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_summary():
    stat1, stat2 = st.columns(2)
    with stat1:
        st.markdown(
            '<div class="stat-card"><div class="stat-label">Plant categories</div>'
            '<div class="stat-value">38 classes</div></div>',
            unsafe_allow_html=True,
        )
    with stat2:
        st.markdown(
            '<div class="stat-card"><div class="stat-label">Selected model</div>'
            '<div class="stat-value">ResNet18</div></div>',
            unsafe_allow_html=True,
        )


def render_upload_heading(max_images):
    st.markdown(
        '<div class="section-heading">Analyze leaf images</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="section-copy">Upload up to {max_images} JPG or PNG images '
        'in one batch. You can preview them before running classification.</div>',
        unsafe_allow_html=True,
    )


def render_disclaimer_and_footer():
    st.markdown(
        """
        <div class="disclaimer">
            <strong>Important note:</strong> PlantCare AI is an academic prototype.
            Predictions are generated by a machine-learning model and are not a
            professional agricultural diagnosis. Accuracy on field photos was about 60%. Image quality, lighting, camera
            conditions, and differences from the training dataset may affect results.
            Confirm important decisions with a qualified agricultural expert.
        </div>

        <div class="footer">
            PlantCare AI · K15 Plant Disease Classification<br>
            ResNet18 fine-tuned on PlantVillage and PlantDoc
        </div>
        """,
        unsafe_allow_html=True,
    )
