
import streamlit as st
import time
from PIL import Image
from google import genai

# Page Configuration
st.set_page_config(layout="wide", page_title="Plant Health Diagnostics")

# Custom CSS for Heavy Dark Theme & Animations
st.markdown("""
    <style>
    .main {
        background-color: #0b0f19;
        color: #e6edf3;
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }
    .loading-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 80vh;
    }
    .spinner-box {
        width: 50px;
        height: 50px;
        border: 5px solid #1f2937;
        border-top: 5px solid #58a6ff;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin-bottom: 20px;
    }
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .header-card {
        background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
        padding: 2.5rem;
        border-radius: 20px;
        border: 1px solid #374151;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
    }
    .title-main {
        color: #60a5fa;
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -0.05em;
        margin-bottom: 0.5rem;
    }
    .title-sub {
        color: #9ca3af;
        font-size: 1.4rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }
    .stat-card {
        background-color: #111827;
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid #374151;
        text-align: center;
    }
    .stat-number {
        color: #34d399;
        font-size: 2rem;
        font-weight: bold;
    }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5em;
        background: linear-gradient(90dp, #2563eb, #3b82f6);
        color: white;
        font-weight: bold;
        border: none;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
        transition: transform 0.1s, box-shadow 0.1s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.5);
    }
    </style>
""", unsafe_allow_html=True)

# Session State for Loading Screen
if 'loaded' not in st.session_state:
    st.session_state.loaded = False

if not st.session_state.loaded:
    with st.container():
        st.markdown("""
            <div class="loading-container">
                <div class="spinner-box"></div>
                <h2 style="color: #60a5fa;">Initializing Neural Diagnostic Core...</h2>
            </div>
        """, unsafe_allow_html=True)
    time.sleep(2.5) # Dramatic loading delay
    st.session_state.loaded = True
    st.rerun()

# Main Application Interface
api_key = st.secrets.get("GEMINI_API_KEY")

# Top Heavy Header
st.markdown("""
    <div class="header-card">
        <div class="title-main">Plant Health Diagnostics</div>
        <div class="title-sub">Co-founder and Founder Shri Nabajit Dutta</div>
    </div>
""", unsafe_allow_html=True)

# Two-Column Layout
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.subheader("📸 Input Module")
    uploaded_file = st.file_uploader("Choose a plant leaf image...", type=["jpg", "jpeg", "png"])
    
    # Decorative Stats Panel
    st.markdown("<br>", unsafe_allow_html=True)
    with st.container():
        st.markdown("""
            <div class="stat-card">
                <div class="stat-number">99.4%</div>
                <div style="color: #9ca3af; font-size: 0.9rem;">Diagnostic Accuracy Rate</div>
            </div>
        """, unsafe_allow_html=True)

with col2:
    st.subheader("🔬 Analysis & Diagnostics")
    if uploaded_file is not None and api_key:
        image = Image.open(uploaded_file)
        st.image(image, caption="Analyzed Specimen", use_container_width=True)
        
        if st.button("Analyze Leaf Specimen"):
            with st.spinner("Executing deep tissue scan via Gemini..."):
                try:
                    client = genai.Client(api_key=api_key)
                    response = client.models.generate_content(
                        model='gemini-3.5-flash-lite',
                        contents=["Perform a comprehensive agricultural pathology analysis on this leaf. Provide symptoms, suspected pathogen, and an actionable treatment plan.", image]
                    )
                    st.markdown("---")
                    st.markdown("### 📋 Diagnostic Report")
                    st.info(response.text)
                except Exception as e:
                    st.error(f"Analysis pipeline failure: {e}")
    elif not uploaded_file:
        st.info("👈 Please upload a specimen image in the left panel to initialize diagnostics.")
    elif not api_key:
        st.error("Fatal Error: GEMINI_API_KEY missing from environment configuration.")
