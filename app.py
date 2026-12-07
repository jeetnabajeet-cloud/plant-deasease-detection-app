
import google.generativeai as genai
from PIL import Image
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="BioGuard AI Professional", page_icon="🌱", layout="wide"
)

# API Key Configuration
api_key = st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error(
        "Gemini API Key not found. Please set it in Streamlit secrets or"
        " GitHub secrets."
    )
else:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

st.title("🌱 BioGuard AI Professional")
st.markdown(
    "**Enterprise-Grade Plant Health Diagnostic & Pathogen Intelligence System**"
)

uploaded_file = st.file_uploader(
    "Choose a plant leaf image...", type=["jpg", "png", "jpeg"]
)

if uploaded_file is not None and api_key:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Leaf Specimen", use_container_width=True)

    if st.button("🔍 Scan Leaf"):
        with st.spinner("Analyzing leaf specimen with Gemini..."):
            try:
                prompt = (
                    "You are an expert plant pathologist. Analyze this image of"
                    " a plant leaf. Identify the plant species, detect if there"
                    " is any disease or deficiency, describe the symptoms, and"
                    " suggest actionable treatment or remedial measures. Provide"
                    " the response in a structured format."
                )
                response = model.generate_content([prompt, image])
                st.subheader("Diagnostic Results:")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error during analysis: {e}")
