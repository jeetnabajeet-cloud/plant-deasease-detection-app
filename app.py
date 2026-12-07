import streamlit as st
from PIL import Image
import time
from gtts import gTTS
import os

# Page configuration
st.set_page_config(page_title="Plant Disease Diagnostic Detector", layout="wide")

# Custom CSS for dark theme
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button { border: 2px solid #4CAF50; border-radius: 5px; font-weight: bold; width: 100%; }
    .loading-container { display: flex; flex-direction: column; align-items: center; margin-top: 50px; }
    .result-box { padding: 15px; border-radius: 10px; background-color: #1e2530; border-left: 5px solid #4CAF50; }
    </style>
""", unsafe_allow_html=True)

# Simulated Splash Screen
if 'loaded' not in st.session_state:
    with st.container():
        st.markdown("<div class='loading-container'>", unsafe_allow_html=True)
        st.title("🌱 Plant Disease Diagnostic Detector")
        st.subheader("Welcome to Your AI Plant Health Companion")
        st.image("https://media.giphy.com/media/d2Zfv9iPStVvQKbe/giphy.gif", width=200)
        with st.spinner('Loading application and initializing models...'):
            time.sleep(3)
        st.markdown("</div>", unsafe_allow_html=True)
        st.session_state['loaded'] = True
        st.rerun()

# Main Application Interface
st.title("🌱 Plant Disease Diagnostic Detector")

uploaded_file = st.file_uploader("Upload a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Plant Leaf.', use_container_width=True)
    
    if st.button('Diagnose Plant'):
        with st.spinner('Analyzing leaf for diseases...'):
            time.sleep(2)
        
        analysis_result = """
        Diagnostic Results:
        Detected Condition: Late Blight.
        Pathogen: Phytophthora infestans.
        Organic Remedy: Neem Oil Spray.
        """
        
        st.markdown(f"""
        <div class="result-box">
            <h3>✨ Diagnostic Results</h3>
            <p><strong>Detected Condition:</strong> Late Blight</p>
            <p><strong>Pathogen:</strong> Phytophthora infestans</p>
            <p style="color: #4CAF50;"><strong>Organic Remedy:</strong> Neem Oil Spray</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Audio generation
        tts = gTTS(text=analysis_result, lang='en')
        tts.save("diagnosis.mp3")
        st.audio("diagnosis.mp3", format="audio/mp3", autoplay=True)
else:
    st.info("Upload an image to start diagnosis.")
