import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="PETER MUASYA | Portfolio", page_icon="💼", layout="wide")

# --- SIDEBAR / CONTACT INFO ---
st.sidebar.title("📬 Contact Info")
st.sidebar.write("📍 Nairobi, Kenya")
st.sidebar.write("📧 gauchopietro15@gmail.com")
st.sidebar.write("🔗 [GitHub](https://github.com)")  # You can add your username link later!
st.sidebar.write("💼 [LinkedIn](https://linkedin.com)")

# --- HERO SECTION ---
st.title("👋 Welcome to My Portfolio")
st.header("PETER MUASYA")
st.subheader("Algorithmic Trader & Python Automation Developer")
st.write(
    "I specialize in bridging the gap between quantitative financial market analysis and software engineering. "
    "Using Python, I design multi-timeframe structural monitoring tools, automate data pipelines, "
    "and build high-probability trading models."
)
st.write("---")

# --- CORE SKILLS ---
st.header("🛠️ Technical Stack & Expertise")
col1, col2, col3 = st.columns(3)
with col1:
    st.write("**Programming & Tools**")
    st.write("- Python 3\n- VS Code\n- Git / GitHub\n- Command Line Troubleshooting")
with col2:
    st.write("**Data Extraction & Processing**")
    st.write("- Pandas (DataFrames)\n- NumPy\n- BeautifulSoup4 (HTML Parsing)\n- Requests API")
with col3:
    st.write("**Financial Engineering**")
    st.write("- YFinance Integration\n- Multi-Timeframe Confluence (5M / 1H)\n- SMC & ICT Algorithmic Rules\n- Risk Management Modeling")

st.write("---")

# --- HIGHLIGHTED PROJECTS ---
st.header("🚀 Production Projects")

# Project 1
st.subheader("1. High-Probability SMC Structural Market Monitor")
st.write(
    "Developed a multi-timeframe quantitative market engine using `yfinance` and `pandas`. "
    "The script tracks major indices (NASDAQ 100, S&P 500, Dow Jones), Gold (XAUUSD), and Bitcoin. "
    "It filters market noise by verifying structural 1-Hour liquidity sweeps, 5-Minute Inversion Fair Value Gaps (IFVGs), "
    "and triggers alerts exclusively when price matrix entries pull deep into Premium/Discount zones."
)
st.code("""
# Algorithmic check for true trend alignment
if micro_bullish and macro_trend_bullish:
    signal = "🟢 HIGH-PROB BUY"
    tp = structural_high_1h
    sl = current_price - sl_buffer
""", language="python")

# Project 2
st.subheader("2. Automated HTML Parsing & Scraping Engine")
st.write(
    "Built an asset data pipeline using BeautifulSoup to isolate, clean, and extract structured textual "
    "intelligence out of raw, unstructured web HTML layouts."
)

st.write("---")

# --- RESUME INTERACTIVE SECTION ---
st.header("📄 Professional Credentials")
st.write("Click the button below to view or download my complete CV.")
st.download_button(
    label="📥 Download Resume (PDF)",
    data="Resume details for PETER MUASYA - Pursuing Bachelor of Commerce (Accounting Option).",
    file_name="Peter_Muasya_Resume.pdf",
    mime="application/pdf"
)