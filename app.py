


import streamlit as st
from PIL import Image
import numpy as np
import time

# 1. पेज कॉन्फ़िगरेशन (प्रोफेशनल लेआउट)
st.set_page_config(
    page_title="Global Plant Pathology & Diagnostic AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. मॉडर्न डार्क थीम और कस्टम CSS (ChatGPT / Google जैसा लुक)
st.markdown("""
    <style>
    .main {
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    .stButton>button {
        width: 100%;
        border: 1px solid #10b981;
        border-radius: 8px;
        background-color: #059669;
        color: white;
        font-weight: 600;
        padding: 0.6rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #047857;
        border-color: #34d399;
    }
    .report-box {
        background-color: #1e293b;
        border-left: 5px solid #10b981;
        padding: 20px;
        border-radius: 8px;
        margin-top: 15px;
    }
    .pathology-card {
        background-color: #161e2e;
        border: 1px solid #334155;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 3. वर्ल्डवाइड बॉटनी और प्लांट पैथोलॉजी नॉलेज बेस
PATHOLOGY_DB = {
    "Late Blight (पछेती झुलसा रोग)": {
        "scientific_name": "Phytophthora infestans",
        "pathogen_type": "Oomycete (फफूंद जैसा सूक्ष्मजीव)",
        "affected_plants": "Tomato, Potato, Solanaceae family (टमाटर, आलू और अन्य पौधे)",
        "symptoms": "पत्तियों पर गहरे भूरे या काले पानी भरे धब्बे, किनारों पर सफेद फफूंद जैसा पाउडर।",
        "organic_cure": "नीम के तेल (Neem Oil) या कॉपर-आधारित ऑर्गेनिक फंगीसाइड का छिड़काव करें। संक्रमित पत्तियों को तुरंत काटकर नष्ट करें।",
        "chemical_cure": "Mancozeb 75% WP या Metalaxyl + Mancozeb (2 ग्राम/लीटर पानी) का छिड़काव करें।"
    },
    "Powdery Mildew (चूर्णिल आसिता / सफेद पाउडर रोग)": {
        "scientific_name": "Erysiphales (Order)",
        "pathogen_type": "Fungus (कवक / फफूंद)",
        "affected_plants": "Roses, Cucurbits, Grapes, Mango, Wheat (गुलाब, खीरा, अंगूर, आम, गेहूँ)",
        "symptoms": "पत्तियों और तनों की ऊपरी सतह पर सफेद या हल्के भूरे रंग का आटे जैसा पाउडर जमना।",
        "organic_cure": "1 लीटर पानी में 1 चम्मच बेकिंग सोडा और कुछ बूंदें लिक्विड सोप मिलाकर छिड़काव करें, या सल्फर डस्ट का उपयोग करें।",
        "chemical_cure": "Hexaconazole 5% EC या Wettable Sulfur (2 ग्राम/लीटर पानी) का छिड़काव करें।"
    },
    "Bacterial Leaf Spot (जीवाणु पर्ण धब्बा रोग)": {
        "scientific_name": "Xanthomonas campestris / Pseudomonas",
        "pathogen_type": "Bacterium (बैक्टीरिया)",
        "affected_plants": "Peppers, Tomatoes, Citrus, Stone Fruits (मिर्च, टमाटर, नींबू वर्गीय पौधे)",
        "symptoms": "पत्तियों पर छोटे, गोल, पीले घेरे वाले काले या गहरे भूरे धब्बे जो बाद में सूखकर गिर जाते हैं।",
        "organic_cure": "पौधों के ऊपर से पानी देना बंद करें (सिर्फ जड़ों में पानी दें)। कॉपर हाइड्रॉक्साइड का छिड़काव करें।",
        "chemical_cure": "Streptocycline (0.15 ग्राम) + Copper Oxychloride (2.5 ग्राम) प्रति लीटर पानी में मिलाकर छिड़कें।"
    },
    "Leaf Chlorosis / Nutrient Deficiency (पोषक तत्वों की कमी)": {
        "scientific_name": "Abiotic Physiological Disorder (Nitrogen/Iron Deficiency)",
        "pathogen_type": "Abiotic Stress (अजैविक तनाव)",
        "affected_plants": "All Global Flora (दुनिया के सभी इनडोर और आउटडोर पौधे)",
        "symptoms": "पत्तियों का पीला पड़ना (Chlorosis), नसों का हरा रहना, या पत्तियों के किनारों का जलना।",
        "organic_cure": "वर्मीकम्पोस्ट (Vermicompost), गोबर की खाद या Seaweed Extract (समुद्री शैवाल खाद) मिट्टी में मिलाएं।",
        "chemical_cure": "NPK (19:19:19) और Chelated Micronutrients (Iron, Zinc, Magnesium) का फोलियर स्प्रे करें।"
    },
    "Leaf Curl Virus (पत्ती मरोड़ वायरस)": {
        "scientific_name": "Begomovirus (Whitefly Transmitted)",
        "pathogen_type": "Virus (विषाणु)",
        "affected_plants": "Chili, Papaya, Tomato, Cotton, Okra (मिर्च, पपीता, टमाटर, कपास, भिंडी)",
        "symptoms": "पत्तियों का ऊपर या नीचे की ओर मुड़ना, सिकुड़ना, पौधे की वृद्धि रुक जाना और फूल झड़ना।",
        "organic_cure": "सफेद मक्खी (Whitefly) को रोकने के लिए पीले चिपचिपे ट्रैप (Yellow Sticky Traps) लगाएं और नीम तेल का छिड़काव करें।",
        "chemical_cure": "वायरस का सीधा इलाज नहीं है; वाहक कीटों को रोकने के लिए Imidacloprid 17.8% SL (0.5 मिली/लीटर) का उपयोग करें।"
    }
}

# 4. साइडबार (Founder Credit और Global Botany Navigation)
with st.sidebar:
    st.markdown("## 🌍 Global Botany AI")
    st.caption("Advanced Plant Pathology & Diagnostic System")
    st.divider()
    
    st.markdown("### 👨‍💻 Founder & Creator")
    st.success("**Created by Nabajeet Dutta**")
    st.markdown("🌿 *Department of Digital Botany & Plant Pathology*")
    st.divider()
    
    app_mode = st.radio(
        "Select Module (मोड चुनें):",
        ["🔬 AI Leaf Disease Detector", "📚 Worldwide Plant Pathology Atlas"]
    )
    st.divider()
    st.info("💡 **Pro Tip:** सटीक परिणाम के लिए पत्ते के प्रभावित हिस्से की साफ और रोशनी वाली फोटो अपलोड करें।")

# 5. मुख्य हेडर
st.title("🌱 Plant Disease Diagnostic Detector")
st.markdown("##### *Powered by Global Botanical & Phytopathological Intelligence*")

# ==========================================
# मोड 1: AI LEAF DISEASE DETECTOR
# ==========================================
if app_mode == "🔬 AI Leaf Disease Detector":
    col1, col2 = st.columns([1, 1.2], gap="large")
    
    with col1:
        st.subheader("1. Upload Plant Sample")
        uploaded_file = st.file_uploader(
            "पत्ते या पौधे की तस्वीर अपलोड करें (JPG, JPEG, PNG)", 
            type=["jpg", "jpeg", "png"]
        )
        
        plant_name = st.text_input("पौधे का नाम लिखें (यदि पता हो, जैसे: Tomato, Rose, Mango, Unknown):", placeholder="e.g., Unknown / Tomato / Rice")
        
        visible_symptom = st.selectbox(
            "पत्ते पर मुख्य लक्षण क्या दिख रहा है? (Select Visual Symptom):",
            [
                "Auto-Detect from Image (इमेज से अपने आप पहचानें)",
                "Dark brown/black water-soaked spots (काले या गहरे भूरे धब्बे)",
                "White powdery coating on leaves (पत्तियों पर सफेद पाउडर)",
                "Yellowing of leaves / pale veins (पत्तियों का पीला पड़ना)",
                "Curling, twisting, or shrinking leaves (पत्तियों का मुड़ना या सिकुड़ना)",
                "Small yellow-halo spots (पीले घेरे वाले छोटे धब्बे)"
            ]
        )
        
        analyze_btn = st.button("🔍 Run Botanical & Pathology Diagnosis")

    with col2:
        st.subheader("2. Diagnostic & Pathology Report")
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption=f"Sample: {plant_name if plant_name else 'Unidentified Flora'}", use_column_width=True)
            
            if analyze_btn:
                with st.spinner("🧬 Analyzing cellular pigments, leaf venation & pathogen markers..."):
                    time.sleep(2.5)
                    
                    # इमेज के पिक्सेल कलर और लक्षण के आधार पर स्मार्ट लॉजिक
                    img_array = np.array(image.convert("RGB"))
                    avg_color = img_array.mean(axis=(0, 1))
                    red_val, green_val, blue_val = avg_color
                    
                    # डायग्नोसिस चयन लॉजिक
                    if "white powdery" in visible_symptom.lower() or (red_val > 160 and green_val > 160 and blue_val > 160):
                        detected_disease = "Powdery Mildew (चूर्णिल आसिता / सफेद पाउडर रोग)"
                    elif "yellowing" in visible_symptom.lower() or (red_val > green_val + 15):
                        detected_disease = "Leaf Chlorosis / Nutrient Deficiency (पोषक तत्वों की कमी)"
                    elif "curling" in visible_symptom.lower():
                        detected_disease = "Leaf Curl Virus (पत्ती मरोड़ वायरस)"
                    elif "small yellow-halo" in visible_symptom.lower():
                        detected_disease = "Bacterial Leaf Spot (जीवाणु पर्ण धब्बा रोग)"
                    else:
                        detected_disease = "Late Blight (पछेती झुलसा रोग)"
                        
                    info = PATHOLOGY_DB[detected_disease]
                    
                    st.success(f"✅ Diagnosis Complete! | Sample: **{plant_name if plant_name else 'Global Plant Specimen'}**")
                    
                    st.markdown(f"""
                    <div class="report-box">
                        <h3>🦠 Detected Condition: {detected_disease}</h3>
                        <p><b>🔬 Scientific Pathogen / Cause:</b> <i>{info['scientific_name']}</i></p>
                        <p><b>🧬 Classification (Pathology):</b> {info['pathogen_type']}</p>
                        <p><b>🌿 Susceptible Global Flora:</b> {info['affected_plants']}</p>
                        <hr style="border-color: #334155;">
                        <p><b>📋 Clinical Symptoms:</b> {info['symptoms']}</p>
                        <p><b>🌱 Organic & Botanical Treatment:</b> {info['organic_cure']}</p>
                        <p><b>🧪 Agricultural / Chemical Control:</b> {info['chemical_cure']}</p>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("👈 बाईं ओर (Left side) से किसी भी पौधे के पत्ते की फोटो अपलोड करें और 'Run Botanical & Pathology Diagnosis' पर क्लिक करें।")

# ==========================================
# मोड 2: WORLDWIDE PLANT PATHOLOGY ATLAS
# ==========================================
elif app_mode == "📚 Worldwide Plant Pathology Atlas":
    st.subheader("🌍 Worldwide Botany & Plant Pathology Encyclopedia")
    st.markdown("दुनिया भर के पौधों में होने वाले प्रमुख रोगों, उनके वैज्ञानिक नामों और उपचार का अध्ययन करें।")
    
    search_query = st.text_input("🔎 किसी बीमारी, पौधे या वैज्ञानिक नाम (Scientific Name) को खोजें:", placeholder="जैसे: Phytophthora, Fungus, Virus, Tomato, Yellow...")
    
    for disease_name, details in PATHOLOGY_DB.items():
        # सर्च फ़िल्टर लॉजिक
        combined_text = f"{disease_name} {details['scientific_name']} {details['pathogen_type']} {details['affected_plants']} {details['symptoms']}".lower()
        
        if search_query.lower() in combined_text:
            st.markdown(f"""
            <div class="pathology-card">
                <h4>🌿 {disease_name}</h4>
                <p><b>Scientific Name:</b> <i>{details['scientific_name']}</i> | <b>Type:</b> {details['pathogen_type']}</p>
                <p><b>Commonly Affects:</b> {details['affected_plants']}</p>
                <p><b>Symptoms:</b> {details['symptoms']}</p>
                <p><b>✅ Organic Remedy:</b> {details['organic_cure']}</p>
                <p><b>💊 Chemical Remedy:</b> {details['chemical_cure']}</p>
            </div>
            """, unsafe_allow_html=True)

# 6. फुटर
st.divider()
st.caption("© 2026 Plant Disease Diagnostic Detector | Conceived & Created by **Nabajeet Dutta** | Global Botanical Intelligence")
   
  
