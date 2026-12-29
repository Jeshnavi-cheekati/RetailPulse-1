"""RetailPulse Desert Modern UI theme.

Presentation-only styles. This module deliberately does not contain or alter
analytics, data-cleaning, filtering, or reporting logic.
"""

import streamlit as st
from textwrap import dedent

# Desert Modern design tokens
SAND = "#E9DFCE"
IVORY = "#F6F1E8"
TERRACOTTA = "#B96545"
BURNT_CLAY = "#914B38"
OLIVE = "#777B50"
ESPRESSO = "#302821"
CHARCOAL = "#292722"
WARM_GREY = "#777166"
SANDSTONE = "#D6C8B5"

# Backwards-compatible names used by the existing app.
BLACK = CHARCOAL
SIDEBAR = ESPRESSO
CARD = IVORY
CARD_HOVER = "#EFE5D6"
GOLD = TERRACOTTA
WHITE = CHARCOAL
MUTED = WARM_GREY
BORDER = SANDSTONE


def apply_dark_theme():
    """Apply the Desert Modern theme without changing Streamlit app behaviour."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=DM+Serif+Display&display=swap');

    :root {
      --rp-sand: #E9DFCE;
      --rp-ivory: #F6F1E8;
      --rp-terracotta: #B96545;
      --rp-clay: #914B38;
      --rp-olive: #777B50;
      --rp-espresso: #302821;
      --rp-charcoal: #292722;
      --rp-grey: #777166;
      --rp-border: #D6C8B5;
      --rp-shadow: 0 12px 28px rgba(65, 47, 32, .10), 0 3px 8px rgba(65, 47, 32, .07);
    }

    html, body, [class*="css"], .stApp {
      font-family: 'DM Sans', 'Segoe UI', sans-serif !important;
      color: var(--rp-charcoal) !important;
    }
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
      background: var(--rp-sand) !important;
      color: var(--rp-charcoal) !important;
    }
    [data-testid="stMainBlockContainer"], .main .block-container {
      max-width: 1540px;
      padding: 2.15rem clamp(1rem, 3vw, 3rem) 3.5rem;
    }
    [data-testid="stHeader"] {
      background: var(--rp-sand) !important;
      opacity: 1 !important;
    }
    [data-testid="stToolbar"] { background: transparent !important; }
    [data-testid="stHeader"] button, [data-testid="stToolbar"] button {
      color: var(--rp-charcoal) !important;
      opacity: 1 !important;
    }
    [data-testid="stHeader"] svg, [data-testid="stToolbar"] svg {
      color: var(--rp-charcoal) !important;
      fill: currentColor;
      stroke: currentColor;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
      background: var(--rp-espresso) !important;
      border-right: 1px solid rgba(246,241,232,.10);
      min-width: 270px;
    }
    section[data-testid="stSidebar"] > div,
    section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
      background: var(--rp-espresso) !important;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] small,
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
      color: #D8CCBC !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
      color: var(--rp-ivory) !important;
    }
    section[data-testid="stSidebar"] hr {
      border-color: rgba(246,241,232,.16) !important;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] { gap: .38rem; }
    section[data-testid="stSidebar"] div[role="radiogroup"] label {
      background: transparent !important;
      border: 1px solid transparent !important;
      border-radius: 11px !important;
      padding: .62rem .78rem !important;
      transition: background .2s ease, border-color .2s ease, transform .2s ease;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
      background: rgba(246,241,232,.08) !important;
      border-color: rgba(246,241,232,.12) !important;
      transform: translateX(2px);
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
      background: rgba(185,101,69,.20) !important;
      border-left: 3px solid var(--rp-terracotta) !important;
      color: var(--rp-ivory) !important;
    }
    section[data-testid="stSidebar"] div[role="radiogroup"] label p {
      color: #F6F1E8 !important;
    }

    /* Typography */
    h1, h2, h3, h4 {
      color: var(--rp-charcoal) !important;
      font-family: 'DM Serif Display', Georgia, serif !important;
      font-weight: 400 !important;
      letter-spacing: -.35px;
    }
    h1 { font-size: clamp(2rem, 3vw, 2.65rem) !important; }
    h2 { font-size: 1.75rem !important; }
    h3 { font-size: 1.35rem !important; }
    p, li, [data-testid="stMarkdownContainer"] { color: var(--rp-charcoal); }
    [data-testid="stCaptionContainer"], .stCaption {
      color: var(--rp-grey) !important;
    }

    /* KPI cards */
    div[data-testid="stMetric"] {
      position: relative;
      background: var(--rp-ivory) !important;
      border: 1px solid var(--rp-border) !important;
      border-radius: 17px !important;
      padding: 1.15rem 1.2rem !important;
      min-height: 118px;
      box-shadow: var(--rp-shadow);
      transform: perspective(900px) translateY(0) rotateX(0deg);
      transform-origin: center bottom;
      transition: transform .24s ease, box-shadow .24s ease, border-color .24s ease;
      overflow: hidden;
    }
    div[data-testid="stMetric"]::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 4px;
      background: var(--rp-terracotta);
    }
    div[data-testid="stMetric"]:hover {
      transform: perspective(900px) translateY(-5px) rotateX(1.2deg);
      box-shadow: 0 18px 34px rgba(65,47,32,.15), 0 5px 12px rgba(65,47,32,.08);
      border-color: #C69A81 !important;
    }
    div[data-testid="stMetricLabel"] {
      color: var(--rp-grey) !important;
      font-weight: 600 !important;
    }
    div[data-testid="stMetricValue"] {
      color: var(--rp-charcoal) !important;
      font-size: clamp(1.35rem, 2vw, 1.9rem) !important;
      font-weight: 800 !important;
      letter-spacing: -.7px;
    }
    div[data-testid="stMetricDelta"] { font-weight: 600 !important; }

    /* Charts and tables */
    [data-testid="stPlotlyChart"] {
      background: var(--rp-ivory) !important;
      border: 1px solid var(--rp-border);
      border-radius: 17px;
      padding: .35rem .45rem;
      box-shadow: 0 7px 20px rgba(65,47,32,.055);
    }
    [data-testid="stDataFrame"], [data-testid="stTable"] {
      background: var(--rp-ivory) !important;
      border: 1px solid var(--rp-border) !important;
      border-radius: 13px !important;
      overflow: hidden;
    }
    [data-testid="stDataFrame"] * { color: var(--rp-charcoal); }

    /* Inputs and filters */
    .stTextInput input, .stNumberInput input, .stDateInput input,
    .stTextArea textarea {
      background: var(--rp-ivory) !important;
      color: var(--rp-charcoal) !important;
      border: 1px solid var(--rp-border) !important;
      border-radius: 10px !important;
    }
    div[data-baseweb="select"] > div {
      background: var(--rp-ivory) !important;
      border-color: var(--rp-border) !important;
      color: var(--rp-charcoal) !important;
      border-radius: 10px !important;
    }
    div[data-baseweb="popover"], div[data-baseweb="menu"] {
      background: var(--rp-ivory) !important;
      color: var(--rp-charcoal) !important;
    }
    div[data-baseweb="popover"] * { color: var(--rp-charcoal) !important; }
    input:focus, textarea:focus, [data-baseweb="select"] > div:focus-within {
      border-color: var(--rp-terracotta) !important;
      box-shadow: 0 0 0 2px rgba(185,101,69,.16) !important;
    }
    [data-testid="stFileUploaderDropzone"] {
      background: var(--rp-ivory) !important;
      border: 1px dashed #B99F87 !important;
      border-radius: 13px !important;
    }
    [data-testid="stFileUploaderDropzone"] * {
      color: var(--rp-charcoal) !important;
    }

    /* Buttons */
    .stButton button, .stDownloadButton button {
      background: var(--rp-terracotta) !important;
      color: #FFF9F1 !important;
      border: 1px solid var(--rp-terracotta) !important;
      border-radius: 10px !important;
      font-weight: 700 !important;
      min-height: 42px;
      box-shadow: 0 4px 10px rgba(145,75,56,.14);
      transition: transform .18s ease, box-shadow .18s ease, background .18s ease;
    }
    .stButton button:hover, .stDownloadButton button:hover {
      background: var(--rp-clay) !important;
      border-color: var(--rp-clay) !important;
      transform: translateY(-2px);
      box-shadow: 0 8px 16px rgba(145,75,56,.20);
    }
    .stButton button:focus-visible, .stDownloadButton button:focus-visible {
      outline: 3px solid rgba(119,123,80,.55) !important;
      outline-offset: 2px;
    }

    /* High-contrast Streamlit info cards */
    div[data-testid="stAlert"],
    div[data-testid="stAlert"][role="alert"],
    [data-testid="stAlertContent"] {
      background: #F6F1E8 !important;
      background-color: #F6F1E8 !important;
      color: #302821 !important;
      border: 1px solid #D6C8B5 !important;
      border-left: 5px solid #B96545 !important;
      border-radius: 12px !important;
      box-shadow: 0 5px 14px rgba(65,47,32,.07) !important;
      opacity: 1 !important;
    }
    div[data-testid="stAlert"] *,
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] *,
    div[data-testid="stAlertContent"] * {
      color: #302821 !important;
      -webkit-text-fill-color: #302821 !important;
      opacity: 1 !important;
      font-family: 'DM Sans', 'Segoe UI', sans-serif !important;
      font-size: 14px !important;
      line-height: 1.6 !important;
      visibility: visible !important;
    }
    div[data-testid="stAlert"] > div,
    div[data-testid="stAlert"] [data-testid="stAlertContent"] {
      background: #F6F1E8 !important;
      background-color: #F6F1E8 !important;
    }
    div[data-testid="stAlert"] svg {
      color: #B96545 !important;
      fill: currentColor !important;
    }
    details {
      background: var(--rp-ivory) !important;
      border: 1px solid var(--rp-border) !important;
      border-radius: 12px !important;
    }
    hr { border-color: var(--rp-border) !important; }

    /* Brand and stable page header */
    .rp-brand {
      color: #F0C6A8 !important;
      font-family: 'DM Serif Display', Georgia, serif !important;
      font-size: 29px;
      letter-spacing: -.6px;
      margin-bottom: 4px;
    }
    .rp-subtitle {
      color: #C7B8A5 !important;
      font-size: 9px;
      letter-spacing: 1.65px;
      font-weight: 700;
    }
    .rp-page-header {
      display: block !important;
      position: relative !important;
      width: 100% !important;
      box-sizing: border-box !important;
      padding: 0 0 1.25rem !important;
      margin: 0 0 1.5rem !important;
      background: transparent !important;
      border: 0 !important;
      border-bottom: 1px solid var(--rp-border) !important;
      opacity: 1 !important;
      visibility: visible !important;
      transform: none !important;
      animation: none !important;
      overflow: visible !important;
    }
    .rp-page-title {
      display: block !important;
      color: #292722 !important;
      -webkit-text-fill-color: #292722 !important;
      font-family: 'DM Serif Display', Georgia, serif !important;
      font-size: clamp(2rem, 3vw, 2.6rem) !important;
      font-weight: 400 !important;
      line-height: 1.2 !important;
      letter-spacing: -.5px !important;
      margin: 0 !important;
      padding: 0 !important;
      opacity: 1 !important;
      visibility: visible !important;
      transform: none !important;
      animation: none !important;
      overflow-wrap: anywhere;
    }
    .rp-page-description {
      display: block !important;
      color: #777166 !important;
      -webkit-text-fill-color: #777166 !important;
      font-family: 'DM Sans', 'Segoe UI', sans-serif !important;
      font-size: 14px !important;
      font-weight: 400 !important;
      line-height: 1.6 !important;
      margin: 8px 0 0 !important;
      padding: 0 !important;
      opacity: 1 !important;
      visibility: visible !important;
      transform: none !important;
      animation: none !important;
    }
    .rp-footer {
      border-top: 1px solid var(--rp-border);
      text-align: center;
      padding: 24px 0 8px;
      margin-top: 36px;
      color: var(--rp-grey);
      font-size: 12px;
    }

    /* Keep the page header and content stable while scrolling.
       No scroll-linked opacity or position animations are applied. */
    .rp-page-header,
    .rp-page-header * {
      animation: none !important;
      opacity: 1 !important;
      visibility: visible !important;
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
        scroll-behavior: auto !important;
      }
    }
    @media (max-width: 900px) {
      [data-testid="stMainBlockContainer"], .main .block-container {
        padding: 1.35rem 1rem 2.5rem;
      }
      section[data-testid="stSidebar"] { min-width: 230px; }
      div[data-testid="stMetric"] {
        min-height: 105px;
        padding: .9rem !important;
      }
    }
    @media (max-width: 600px) {
      [data-testid="stMainBlockContainer"], .main .block-container {
        padding: 1rem .7rem 2rem;
      }
      [data-testid="stPlotlyChart"] { padding: .1rem; }
      div[data-testid="stMetricValue"] { font-size: 1.25rem !important; }
      .rp-page-title { font-size: 2rem !important; }
      .rp-page-description { font-size: 13px !important; }
    }
    </style>
    """
    st.markdown(dedent(css), unsafe_allow_html=True)


def render_brand():
    html = """
    <div style="padding:10px 0 22px;border-bottom:1px solid rgba(246,241,232,.16);margin-bottom:20px;">
      <div class="rp-brand">◈ RetailPulse</div>
      <div class="rp-subtitle">RETAIL BUSINESS INTELLIGENCE</div>
    </div>
    """
    st.markdown(dedent(html), unsafe_allow_html=True)


def render_page_header(title, description, eyebrow=None):
    """Render a consistent page header.

    The optional eyebrow argument is accepted for backward compatibility with
    older app.py calls, but intentionally not displayed.
    """
    safe_title = str(title)
    safe_description = str(description)

    html = f"""
    <div class="rp-page-header">
      <div class="rp-page-title">{safe_title}</div>
      <div class="rp-page-description">{safe_description}</div>
    </div>
    """
    st.markdown(dedent(html), unsafe_allow_html=True)


def render_footer():
    html = """
    <div class="rp-footer">
      <span style="color:#B96545;font-weight:800;">◈ RetailPulse</span><br>
      Retail Sales Analytics &amp; Business Intelligence<br>
      Built with Python, Pandas, Streamlit and Plotly
    </div>
    """
    st.markdown(dedent(html), unsafe_allow_html=True)
