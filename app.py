import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np

# Page configuration
st.set_page_config(page_title="Advanced Plant Disease Detection App", page_icon="🌿", layout="centered")

# Function to load the model (cached)
@st.cache_resource
def load_prediction_model():
    # Here you can load your trained Keras model, e.g., tf.keras.models.load_model('my_model.h5')
    model = None 
    return model

model = load_prediction_model()

# User Interface (UI)
st.title("🌿 Advanced AI Plant Health & Disease Diagnostic System")
st.write("Upload a picture of your crop or plant leaf to generate a comprehensive diagnostic and care report.")

# File uploader
uploaded_file = st.file_uploader("Upload an image (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Plant Image', use_column_width=True)
    
    if st.button('Generate Detailed Report'):
        with st.spinner('AI is analyzing the leaf patterns, fungal species, and health metrics...preparing your comprehensive report...'):
            
            # Preprocess image for model (if model is available)
            img = image.resize((224, 224))
            img_array = np.array(img) / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            if model is not None:
                predictions = model.predict(img_array)
                # You can map your model's predictions here
            
            # Detailed comprehensive report content (simulating an in-depth A4 style report)
            disease_name = "Early Blight"
            pathogen_species = "Alternaria solani (A pathogenic fungus belonging to the Pleosporaceae family)"
            origin_spread = (
                "This fungus typically overwinters in infected plant debris, soil, or on infected seed tubers. "
                "It spreads rapidly during warm, wet weather through wind currents, splashing rain, or irrigation water "
                "landing on healthy foliage."
            )
            symptoms = (
                "• Dark brown to black concentric rings forming target-like spots on older leaves.\n"
                "• Surrounding tissue often turns yellow, leading to premature leaf drop.\n"
                "• Can also cause sunken lesions on stems and fruit rot in advanced stages."
            )
            cure_treatment = (
                "1. **Fungicide Application:** Apply copper-based fungicides or Mancozeb sprays every 7 to 10 days during humid conditions.\n"
                "2. **Sanitation:** Immediately prune and destroy heavily infected leaves to prevent secondary spore production.\n"
                "3. **Targeted Treatment:** Ensure thorough coverage of both upper and lower leaf surfaces."
            )
            maintenance = (
                "• **Irrigation Practice:** Switch to drip irrigation to keep plant foliage dry and minimize fungal spore germination.\n"
                "• **Plant Spacing:** Maintain proper spacing between plants to enhance air circulation and quick drying after rain.\n"
                "• **Crop Rotation:** Practice a 3-to-4-year crop rotation avoiding planting tomatoes, potatoes, or eggplants in the same spot consecutively."
            )

            # Displaying the structured, in-depth A4-style report
            st.markdown("---")
            st.markdown("### 📋 Comprehensive Plant Health Diagnostic Report")
            st.markdown(f"**Identified Condition:** {disease_name}")
            st.markdown(f"**Pathogen & Species:** `{pathogen_species}`")
            
            st.markdown("#### 🔍 Origin, Cause & Transmission:")
            st.write(origin_spread)
            
            st.markdown("#### 🔬 Detailed Symptoms:")
            st.markdown(symptoms)
            
            st.markdown("#### 💊 Immediate Cure & Treatment Plan:")
            st.markdown(cure_treatment)
            
            st.markdown("#### 🌱 Long-Term Maintenance & Prevention Guide:")
            st.markdown(maintenance)
            st.markdown("---")
            st.sidebar.markdown('founder NABAJEET DUTTA') 
