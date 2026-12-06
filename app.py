 

import streamlit as st
from PIL import Image
import numpy as np

# Page configuration
st.set_page_config(page_title="Advanced Plant Disease Detector", layout="wide")

# Sidebar and Header Information
st.sidebar.title("🌱 App Info")
st.sidebar.info("This advanced AI system detects plant diseases and provides comprehensive treatment solutions.")
st.sidebar.markdown("---")
st.sidebar.header("👑 Founder Info")
st.sidebar.subheader("NABAJEET DUTTA")

st.title("🔬 Advanced Plant Disease Detection System")
st.markdown("### Powered by Deep Learning & Computer Vision")
st.markdown(f"**Developed by**: NABAJEET DUTTA")
st.write("Upload an image of a plant leaf to analyze its health status, identify potential pathogens, and view recommended treatments.")

# File uploader
uploaded_file = st.file_uploader("Choose a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    col1, col2 = st.columns(2)
    
    with col1:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Plant Leaf', use_container_width=True)
    
    with col2:
        if st.button('Analyze and Generate Details'):
            with st.spinner('Detecting disease... please wait.'):
                # Simulating advanced analysis (Replace with actual model prediction)
                st.success("Analysis Complete!")
                
                # Mock Data for Demonstration
                disease_name = "Tomato Early Blight"
                confidence = "98.5%"
                pathogen_type = "Fungus (Alternaria solani)"
                description = "Early blight is a common disease caused by the fungus Alternaria solani. It affects leaves, stems, and fruits."
                
                st.subheader("📊 Diagnostic Results")
                st.metric(label="Disease Detected", value=disease_name)
                st.write(f"**Confidence Level**: {confidence}")
                st.write(f"**Pathogen Type**: {pathogen_type}")
                st.info(description)
                
                st.markdown("---")
                
                # Displaying pathogen visual representation
                st.subheader("🦠 Pathogen Microscopic View")
                # Creating a placeholder for pathogen image - in production, load actual image
                try:
                    # Trying to load a local placeholder or drawing
                    pathogen_img = Image.new('RGB', (300, 200), color = (73, 109, 137))
                    st.image(pathogen_img, caption="Microscopic View of Pathogen (Representative)", use_container_width=True)
                except:
                    st.write("Pathogen image could not be loaded.")
                    
                st.markdown("---")
                
                # Treatment and Medication
                st.subheader("💊 Recommended Treatment & Control")
                treatment_steps = [
                    "Remove and destroy severely infected leaves to prevent spread.",
                    "Apply a copper-based fungicide or specific bio-fungicide every 7-10 days.",
                    "Ensure proper spacing between plants to improve air circulation."
                ]
                
                for i, step in enumerate(treatment_steps, 1):
                    st.write(f"{i}. {step}")
                
                # Placeholder for Medication/Product photo
                st.write("**Recommended Product Type**: Copper Fungicide Spray")
                try:
                    product_img = Image.new('RGB', (200, 200), color = (46, 139, 87))
                    st.image(product_img, caption="Treatment Product Reference", width=200)
                except:
                    pass

else:
    st.info("Please upload an image file to begin the analysis.")
