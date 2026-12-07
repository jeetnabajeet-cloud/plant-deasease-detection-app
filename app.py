import streamlit

import streamlit as st
from PIL import Image
import numpy as np
import time

# App Configuration
st.set_page_config(page_title="Plant Disease Diagnostic Detector", layout="wide")

# Custom Styling for Dark Theme
st.markdown(
    """
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button { border: 2px solid #4CAF50; border-radius: 5px; font-weight: bold; }
    .stSpinner>div>div { border-top-color: #4CAF50 !important; }
    </style>
    """,
    unsafe_allow_html=True
)

# Header Section
st.title("🌱 Plant Disease Diagnostic Detector")
st.subheader("Your AI Plant Health Companion")

# Sidebar for Creator Info
with st.sidebar:
    st.image("https://via.placeholder.com/150", caption="AI Assistant")
    st.write("---")
    st.info("### App Creator")
    st.success("👨‍💻 Created by Nabajeet Dutta")
    st.write("Specialized in global plant health diagnostics.")

# Main Application Logic
uploaded_file = st.file_uploader("Upload a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Plant Leaf.', use_container_width=True)
    
    if st.button('Diagnose Plant'):
        with st.spinner('Analyzing leaf for diseases...'):
            time.sleep(3) # Simulating AI processing
            
        st.write("---")
        st.subheader("Diagnostic Results")
        # Placeholder for AI model prediction
        st.success("Result: Healthy / Specific Disease Detected")
        st.warning("Recommended Treatment: Apply appropriate organic fungicide or adjust watering.")
else:
    st.info("Please upload an image to start the diagnosis.")
