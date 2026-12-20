"""Shared presentation, page styling, and layout components for PlantCare AI."""
import streamlit as st


def configure_page():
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
            --pc-muted: #53645A;
            --pc-border: #E2E9E2;
        }

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
            color: var(--pc-ink);
        }

        ::selection {
            background: #1F6B4A;
            color: #FFFFFF;
        }

        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(circle at 8% 0%, rgba(212, 235, 218, 0.55), transparent 27%),
                linear-gradient(180deg, #FAFCF8 0%, #F5F8F3 100%);
        }

        [data-testid="stHeader"] {
            background: rgba(250, 252, 248, 0.88);
        }

        .block-container {
            max-width: 1120px;
            padding-top: 4.5rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, h4 {
            font-family: 'Manrope', sans-serif !important;
            color: var(--pc-ink) !important;
            letter-spacing: -0.035em;
        }

        /* Default content text stays dark on the light page background.
           Hero text is styled separately below to stay light on green. */
        .main [data-testid="stMarkdownContainer"] p:not(.hero-copy),
        .main [data-testid="stMarkdownContainer"] li,
        .main label {
            color: #263B2F;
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
            color: #D9F0DF;
            font-size: 12px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.13em;
            margin-bottom: 10px;
        }

        .hero-title {
            color: #FFFFFF !important;
            font-family: 'Manrope', sans-serif;
            font-size: clamp(28px, 4vw, 43px);
            line-height: 1.12;
            font-weight: 800;
            letter-spacing: -0.045em;
            margin: 0 0 12px 0;
        }

        /* High-specificity rule prevents Streamlit Markdown defaults from
           turning the hero paragraph dark on its green background. */
        div[data-testid="stMarkdownContainer"] .hero p.hero-copy,
        .hero .hero-copy {
            max-width: 700px;
            color: #F0F8F1 !important;
            -webkit-text-fill-color: #F0F8F1 !important;
            line-height: 1.65;
            font-size: 15px;
            margin: 0;
            opacity: 1 !important;
        }

        .hero .hero-kicker {
            color: #D9F0DF !important;
            -webkit-text-fill-color: #D9F0DF !important;
        }

        .hero .hero-title {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        .hero .hero-pill {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        .hero-pill {
            display: inline-block;
            margin-top: 19px;
            padding: 7px 12px;
            border: 1px solid rgba(255,255,255,0.38);
            border-radius: 999px;
            color: #FFFFFF !important;
            font-size: 12px;
            background: rgba(255,255,255,0.10);
        }

        .stat-card {
            border: 1px solid var(--pc-border);
            border-radius: 16px;
            background: rgba(255,255,255,0.92);
            padding: 16px 18px;
            min-height: 91px;
            box-shadow: 0 4px 15px rgba(35, 65, 45, 0.035);
        }

        .stat-label {
            color: var(--pc-muted) !important;
            font-size: 12px;
            margin-bottom: 5px;
        }

        .stat-value {
            color: var(--pc-green-dark) !important;
            font-family: 'Manrope', sans-serif;
            font-size: 21px;
            font-weight: 800;
        }

        .section-heading {
            font-family: 'Manrope', sans-serif;
            font-weight: 800;
            font-size: 22px;
            color: var(--pc-ink) !important;
            letter-spacing: -0.03em;
            margin: 1.2rem 0 0.25rem 0;
        }

        .section-copy {
            color: #53645A !important;
            font-size: 13px;
            line-height: 1.55;
            margin-bottom: 1rem;
        }

        .result-title {
            color: #53645A !important;
            font-size: 11px;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            font-weight: 700;
            margin-bottom: 7px;
        }

        .result-label {
            font-family: 'Manrope', sans-serif;
            color: var(--pc-green-dark) !important;
            font-size: 19px;
            line-height: 1.3;
            font-weight: 800;
            margin-bottom: 10px;
        }

        .confidence-number {
            color: var(--pc-green-dark) !important;
            font-family: 'Manrope', sans-serif;
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.04em;
        }

        /* Primary action buttons: explicitly style the button and every nested label element.
           This avoids dark text inheriting from Streamlit's default theme on the green button. */
        div[data-testid="stButton"] > button[kind="primary"],
        div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
        .stButton > button[kind="primary"] {
            background: var(--pc-green) !important;
            border: 1px solid var(--pc-green) !important;
            border-radius: 12px !important;
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
            font-weight: 700 !important;
            min-height: 46px;
            transition: all 0.18s ease;
        }

        div[data-testid="stButton"] > button[kind="primary"] *,
        div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] *,
        .stButton > button[kind="primary"] * {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
            opacity: 1 !important;
        }

        div[data-testid="stButton"] > button[kind="primary"]:hover,
        div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"]:hover {
            background: var(--pc-green-dark) !important;
            border-color: var(--pc-green-dark) !important;
            transform: translateY(-1px);
        }

        /* Keep body text readable and avoid low-contrast default grey labels. */
        [data-testid="stMarkdownContainer"] p:not(.hero-copy),
        [data-testid="stMarkdownContainer"] li,
        [data-testid="stFileUploader"] label,
        [data-testid="stFileUploader"] small,
        [data-testid="stFileUploader"] span {
            color: #263B2F !important;
            -webkit-text-fill-color: #263B2F !important;
        }

        [data-testid="stMetricLabel"],
        [data-testid="stCaptionContainer"] {
            color: #53645A !important;
        }

        [data-testid="stFileUploader"] {
            background: #FBFDFB;
            border: 1px dashed #A9C6B0;
            border-radius: 14px;
            padding: 10px;
        }

        [data-testid="stFileUploader"] label,
        [data-testid="stFileUploader"] small,
        [data-testid="stFileUploader"] span {
            color: #263B2F !important;
        }

        [data-testid="stExpander"] {
            border: 1px solid var(--pc-border);
            border-radius: 14px;
            background: white;
        }

        [data-baseweb="tab-list"] {
            gap: 8px;
            border-bottom: 1px solid var(--pc-border);
        }

        [data-baseweb="tab"] {
            color: #53645A !important;
            font-weight: 700 !important;
            border-radius: 10px 10px 0 0;
            padding: 10px 16px;
        }

        [data-baseweb="tab"][aria-selected="true"] {
            color: #164B36 !important;
            background: #EAF4ED !important;
        }

        .disclaimer {
            background: #F1F5EF;
            border-left: 4px solid #7BA887;
            color: #405248 !important;
            border-radius: 8px;
            padding: 12px 15px;
            font-size: 12px;
            line-height: 1.6;
            margin-top: 1.25rem;
        }

        .footer {
            border-top: 1px solid var(--pc-border);
            margin-top: 2.5rem;
            padding-top: 18px;
            text-align: center;
            color: #53645A !important;
            font-size: 11px;
        }

        @media (max-width: 700px) {
            .block-container {
                padding: 1.25rem 1rem 2rem 1rem;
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
            <span class="hero-pill">Powered by ResNet18 + Data Augmentation</span>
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


def render_disclaimer_and_footer():
    st.markdown(
        """
        <div class="disclaimer">
            <strong>Important note:</strong> PlantCare AI is an academic prototype.
            Predictions are generated by a machine-learning model and are not a
            professional agricultural diagnosis. Image quality, lighting, camera
            conditions, and differences from the training dataset may affect results.
            Confirm important decisions with a qualified agricultural expert.
        </div>
        <div class="footer">
            PlantCare AI · K15 Plant Disease Classification<br>
            ResNet18 fine-tuned on the PlantVillage dataset
        </div>
        """,
        unsafe_allow_html=True,
    )
