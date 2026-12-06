 

import streamlit as st
from PIL import Image

# 1. डिक्शनरी में बीमारियों की जानकारी और इलाज
disease_data = {
    "Tomato Early Blight": {
        "treatment_steps": [
            "Remove and destroy severely infected leaves to prevent spread.",
            "Apply a copper-based fungicide or specific bio-fungicide every 7-10 days."
        ],
        "medication": "Copper Fungicide Spray",
        "description": "Early blight is a common fungal disease causing dark spots on leaves."
    },
    "Potato Late Blight": {
        "treatment_steps": [
            "Remove and destroy infected foliage immediately.",
            "Apply approved fungicides and ensure good air circulation."
        ],
        "medication": "Fungicide Spray",
        "description": "Late blight causes rapid decay of leaves and tubers."
    }
}

st.title("Plant Disease Detector")

uploaded_file = st.file_uploader("Upload a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Plant Leaf', use_container_width=True)
    
    if st.button('Analyze and Generate Details'):
        with st.spinner('Detecting disease... please wait.'):
            # यहाँ पर मॉडल का प्रेडिक्शन लॉजिक आएगा
            # अभी डेमो के लिए 'Tomato Early Blight' मान रहे हैं
            detected_disease = "Tomato Early Blight" 
            st.success("Analysis Complete!")
            
        if detected_disease in disease_data:
            info = disease_data[detected_disease]
            
            st.subheader(f"Disease: {detected_disease}")
            st.write(f"**Description:** {info['description']}")
            
            st.subheader("Recommended Treatment & Control")
            for step in info['treatment_steps']:
                st.write(f"- {step}")
                
            st.write(f"**Recommended Product Type:** {info['medication']}")
        else:
            st.warning("Disease details not found in database.")
else:
    st.info("Please upload an image file to begin the analysis.")
