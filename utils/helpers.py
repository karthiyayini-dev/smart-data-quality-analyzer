
import streamlit as st
import plotly.io as pio


def apply_theme():
    # Apply dark theme to Plotly charts throughout the application
    pio.templates.default = "plotly_dark"

    st.markdown(
        """
        <style>
        /* ---------- GLOBAL THEME ---------- */
        :root {
            --bg-main: #0b1020;
            --bg-sidebar: #0e1629;
            --bg-card: #151f35;
            --bg-card-hover: #1b2943;
            --border: #263550;
            --text-main: #edf2ff;
            --text-muted: #91a0ba;
            --accent: #8b7cff;
            --accent-blue: #48a9ff;
            --success: #35d6a0;
        }

        html, body, [data-testid="stAppViewContainer"] {
            background: var(--bg-main);
            color: var(--text-main);
            font-family: Inter, "Segoe UI", sans-serif;
        }

        [data-testid="stHeader"] {
            background: rgba(11, 16, 32, 0.85);
        }

        [data-testid="stMain"] {
            background: var(--bg-main);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1500px;
        }

        /* ---------- SIDEBAR ---------- */
        [data-testid="stSidebar"] {
            background: var(--bg-sidebar);
            border-right: 1px solid var(--border);
        }

        [data-testid="stSidebar"] > div:first-child {
            padding: 1.5rem 1rem;
        }

        [data-testid="stSidebar"] h1 {
            color: #ffffff;
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: -1px;
        }

        [data-testid="stSidebar"] .stCaption {
            color: var(--text-muted);
            letter-spacing: 1.5px;
            font-size: 0.65rem;
        }

        [data-testid="stSidebar"] label {
            color: #b9c5dc !important;
            font-weight: 600;
        }

        /* Sidebar navigation */
        [data-testid="stSidebar"] [data-testid="stRadio"] > div {
            gap: 7px;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            background: transparent;
            border: 1px solid transparent;
            border-radius: 10px;
            padding: 9px 12px;
            transition: all 0.2s ease;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
            background: var(--bg-card-hover);
            border-color: var(--border);
        }

        /* ---------- HEADINGS ---------- */
        h1, h2, h3, h4 {
            color: var(--text-main) !important;
            font-weight: 700 !important;
            letter-spacing: -0.5px;
        }

        h1 {
            font-size: 2.2rem !important;
        }

        h2 {
            font-size: 1.55rem !important;
        }

        h3 {
            font-size: 1.2rem !important;
        }

        p, li, label, span {
            color: inherit;
        }

        [data-testid="stCaptionContainer"] {
            color: var(--text-muted);
        }

        /* ---------- KPI METRIC CARDS ---------- */
        [data-testid="stMetric"] {
            background: linear-gradient(145deg, #17233b, #111a2e);
            border: 1px solid var(--border);
            border-radius: 15px;
            padding: 20px 22px;
            min-height: 125px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.16);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        [data-testid="stMetric"]:hover {
            transform: translateY(-3px);
            border-color: var(--accent);
        }

        [data-testid="stMetricLabel"] {
            color: var(--text-muted) !important;
            font-size: 0.85rem;
            font-weight: 600;
        }

        [data-testid="stMetricValue"] {
            color: #ffffff !important;
            font-size: 2rem;
            font-weight: 800;
        }

        [data-testid="stMetricDelta"] {
            font-size: 0.8rem;
        }

        /* ---------- INPUTS ---------- */
        input, textarea {
            background: #111a2d !important;
            color: #edf2ff !important;
            border: 1px solid var(--border) !important;
            border-radius: 9px !important;
        }

        [data-baseweb="select"] > div {
            background: #111a2d !important;
            border-color: var(--border) !important;
            border-radius: 9px !important;
            color: #edf2ff !important;
        }

        [data-testid="stFileUploader"] {
            background: #131e33;
            border: 1px dashed #465779;
            border-radius: 13px;
            padding: 12px;
        }

        [data-testid="stFileUploader"]:hover {
            border-color: var(--accent);
        }

        [data-testid="stCheckbox"] label,
        [data-testid="stRadio"] label {
            color: #dce5f7 !important;
        }

        /* ---------- BUTTONS ---------- */
        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stFormSubmitButton"] > button {
            background: linear-gradient(100deg, #7868f6, #4b8df5);
            color: #ffffff !important;
            border: none;
            border-radius: 9px;
            padding: 0.55rem 1.15rem;
            font-weight: 650;
            transition: all 0.2s ease;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover {
            background: linear-gradient(100deg, #6555e9, #367ce8);
            box-shadow: 0 5px 18px rgba(100, 100, 255, 0.25);
            transform: translateY(-1px);
        }

        /* ---------- DATA TABLES ---------- */
        [data-testid="stDataFrame"],
        [data-testid="stTable"] {
            background: #111a2d;
            border: 1px solid var(--border);
            border-radius: 12px;
            overflow: hidden;
        }

        [data-testid="stDataFrame"] iframe {
            border-radius: 12px;
        }

        /* ---------- CHART CONTAINERS ---------- */
        [data-testid="stPlotlyChart"] {
            background: #121c30;
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 10px;
            margin-top: 10px;
            margin-bottom: 18px;
        }

        [data-testid="stVegaLiteChart"],
        [data-testid="stArrowVegaLiteChart"] {
            background: #121c30;
            border-radius: 14px;
            padding: 8px;
        }

        /* ---------- ALERTS ---------- */
        [data-testid="stAlert"] {
            border-radius: 11px;
            border: 1px solid var(--border);
        }

        /* ---------- PROGRESS ---------- */
        [data-testid="stProgressBar"] > div {
            background: #25324c;
            border-radius: 20px;
        }

        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(90deg, #7868f6, #48a9ff);
            border-radius: 20px;
        }

        /* ---------- DIVIDERS & FORMS ---------- */
        hr {
            border-color: var(--border);
        }

        [data-testid="stForm"] {
            background: #131e33;
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 20px;
        }

        /* ---------- CUSTOM HEADER ---------- */
        .topline {
            color: #a7b5d0;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 3px;
            margin-bottom: 15px;
        }

        .topline span {
            color: var(--accent-blue);
            letter-spacing: 1.5px;
        }

        /* ---------- WELCOME HERO ---------- */
        .hero {
            background:
                radial-gradient(circle at 85% 15%, rgba(113, 95, 255, 0.24), transparent 35%),
                linear-gradient(135deg, #172440, #10192c 70%);
            border: 1px solid #344467;
            border-radius: 22px;
            padding: 55px 48px;
            margin: 20px 0;
            box-shadow: 0 15px 40px rgba(0,0,0,0.22);
        }

        .hero .eyebrow {
            color: #8e9dff;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 3px;
            margin-bottom: 18px;
        }

        .hero h1 {
            font-size: 3.2rem !important;
            line-height: 1.15;
            color: #ffffff !important;
            margin-bottom: 18px;
        }

        .hero h1 span {
            color: #9c91ff;
        }

        .hero p {
            color: #aebbd2;
            font-size: 1.05rem;
            line-height: 1.8;
            max-width: 680px;
        }

        /* ---------- SCROLLBAR ---------- */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #0b1020;
        }

        ::-webkit-scrollbar-thumb {
            background: #344363;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #7868f6;
        }

        /* ---------- RESPONSIVE ---------- */
        @media (max-width: 768px) {
            .block-container {
                padding: 1rem;
            }

            .hero {
                padding: 30px 22px;
            }

            .hero h1 {
                font-size: 2.2rem !important;
            }
        }

        
/* ===== RADIANT FONT COLORS ACROSS ALL MODULES ===== */

/* Main text */
html, body, [data-testid="stAppViewContainer"],
[data-testid="stMain"], p, li, label,
.stMarkdown, .stText {
    color: #F4F7FF !important;
}

/* Main page title */
h1 {
    color: #FFFFFF !important;
    text-shadow: 0 0 14px rgba(0, 229, 255, 0.22);
}

/* Section headings */
h2, h3, h4 {
    color: #B69CFF !important;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #E0EAFF !important;
}

/* Sidebar brand */
[data-testid="stSidebar"] h1 {
    color: #00E5FF !important;
    text-shadow: 0 0 12px rgba(0, 229, 255, 0.4);
}

/* Captions and secondary text */
[data-testid="stCaptionContainer"],
.stCaption {
    color: #B9C9E8 !important;
}

/* Metric numbers */
[data-testid="stMetricValue"] {
    color: #00E5FF !important;
    font-weight: 800 !important;
    text-shadow: 0 0 10px rgba(0, 229, 255, 0.2);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #D6C8FF !important;
    font-weight: 700 !important;
}

/* Input text */
input, textarea,
[data-baseweb="select"] *,
[data-testid="stFileUploader"] * {
    color: #FFFFFF !important;
}

/* Buttons */
.stButton button,
.stDownloadButton button,
[data-testid="stFormSubmitButton"] button {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

/* Success messages */
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #F4F7FF !important;
}

/* Data tables */
[data-testid="stDataFrame"] {
    color: #F4F7FF !important;
}

/* Progress and highlighted text */
.hero h1 span {
    color: #00E5FF !important;
    text-shadow: 0 0 18px rgba(0, 229, 255, 0.35);
}

.topline {
    color: #FFFFFF !important;
}

.topline span {
    color: #00E5FF !important;
}


        </style>
        """,
        unsafe_allow_html=True
    )
