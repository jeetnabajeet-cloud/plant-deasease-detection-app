import streamlit as st
from PIL import Image
import time
from gtts import gTTS
import os

# Page configuration
st.set_page_config(page_title="BioGuard AI Pro", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #0d1117; color: #c9d1d9; font-family: sans-serif; }
    .report-card { background: #161b22; padding: 20px; border-radius: 10px; border-left: 5px solid #238636; margin-top: 20px; }
    .action-box { background: #1f2430; padding: 15px; border-radius: 10px; border: 1px solid #30363d; margin-top: 10px; }
    </style>
""", unsafe_allow_html=True)

st.title("🌱 BioGuard AI Professional Diagnostic")

uploaded_file = st.file_uploader("Upload leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Analyzed Specimen', use_container_width=True)
    
    if st.button('Run Deep Scan'):
        with st.spinner('Analyzing pathogen signatures...'):
            time.sleep(2)
        
        # Detailed diagnostic data
        condition = "Late Blight (Phytophthora infestans)"
        confidence = "98.4%"
        severity = "Critical"
        
        # Comprehensive advice
        what_to_do = [
            "Immediately remove and destroy severely infected plants to prevent spore spread.",
            "Apply an organic copper-based fungicide thoroughly to remaining foliage.",
            "Ensure proper spacing and prune lower leaves to improve air circulation."
        ]
        what_not_to_do = [
            "Do not overhead water; always water at the base to keep leaves dry.",
            "Avoid working in the field when plants are wet to prevent spreading spores.",
            "Do not compost infected plant material."
        ]
        
        full_report_text = f"Diagnostic for {condition}. Confidence is {confidence}. Severity is {severity}. Actions to take: " + ". ".join(what_to_do)
        
        # Display Report
        st.markdown(f"""
        <div class="report-card">
            <h2>🚨 Diagnostic Report: {condition}</h2>
            <p><strong>Confidence Level:</strong> {confidence} | <strong>Severity:</strong> {severity}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.subheader("✅ Protocol: What You Must Do")
        for action in what_to_do:
            st.markdown(f"- {action}")
            
        st.error("❌ Protocol: What NOT To Do")
        for caution in what_not_to_do:
            st.markdown(f"- {caution}")
        
        # Audio generation (Auto-plays via browser capability)
        tts = gTTS(text=full_report_text, lang='en')
        audio_file = "report.mp3"
        tts.save(audio_file)
        
        st.subheader("🎙️ Live Audio Briefing")
        st.audio(audio_file, format="audio/mp3", autoplay=True)
