  
import streamlit as st
import google.generativeai as genai
from PIL import Image

st.set_page_config(layout="wide")
st.title("Plant Health Diagnostics")

api_key = st.secrets.get("GEMINI_API_KEY")

uploaded_file = st.file_uploader("Choose a plant leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and api_key:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Leaf", use_container_width=True)
    
    if st.button("Analyze Leaf"):
        with st.spinner("Analyzing with Gemini..."):
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-3.5-flash-lite')
                response = model.generate_content(["Analyze this plant leaf for diseases and suggest care.", image])
                st.subheader("Diagnosis Results")
                st.write(response.text)
            except Exception as e:
                st.error(f"Analysis error: {e}")
elif not api_key:
    st.error("GEMINI_API_KEY not found in Streamlit secrets.")
