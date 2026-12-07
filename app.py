 
import streamlit as st
import google.genai as genai
from PIL import Image

# Page Configuration
st.set_page_config(layout="wide", page_title="Plant Health Diagnostics")

# Custom CSS for High-End Dark Theme
st.markdown("""
    <style>
    .main {
        background-color: #0d1117;
        color: #c9d1d9;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .header-container {
        background: linear-gradient(90deg, #161b22, #30363d);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid #30363d;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    }
    .header-title {
        color: #58a6ff;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .header-subtitle {
        color: #8b949e;
        font-size: 1.2rem;
        font-weight: 500;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #238636;
        color: white;
        font-weight: bold;
        border: none;
    }
    .stButton>button:hover {
        background-color: #2ea043;
    }
    </style>
""", unsafe_allow_html=True)

# Custom Header
with st.container():
    st.markdown("""
        <div class="header-container">
            <div class="header-title">Plant Health Diagnostics</div>
            <div class="header-subtitle">Co-founder and Founder Shri Nabajit Dutta</div>
        </div>
    """, unsafe_allow_html=True)

# API Key Retrieval
api_key = st.secrets.get("GEMINI_API_KEY")

uploaded_file = st.file_uploader("Choose a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and api_key:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Leaf", use_container_width=True)
    
    if st.button("Analyze Leaf"):
        with st.spinner("Analyzing with Gemini 3.5 Flash..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-3.5-flash-lite',
                    contents=["Analyze this plant leaf for diseases and provide a breakdown and action plan.", image]
                )
                st.subheader("Diagnosis Results")
                st.write(response.text)
            except Exception as e:
                st.error(f"Analysis error: {e}")
elif not api_key:
    st.error("GEMINI_API_KEY not found in Streamlit secrets.")
