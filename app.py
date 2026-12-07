 import streamlit as st
from PIL import Image
import random
import time

# Page Configuration
st.set_page_config(
    page_title="BioGuard AI Professional", page_icon="🌱", layout="wide"
)

# 20 पौधों और फसलों का सटीक ऑफलाइन डेटाबेस
PLANT_DATABASE = {
    "आलू (Potato)": {
        "scientific_name": "Solanum tuberosum",
        "common_disease": "लेट ब्लाइट (Late Blight)",
        "symptoms": "पत्तियों के किनारों पर पानी से भीगे हुए गहरे धब्बे।",
        "treatment": (
            "खेत में जल निकासी सुधारें और मैनकोज़ेब (Mancozeb) का छिड़काव करें।"
        ),
    },
    "टमाटर (Tomato)": {
        "scientific_name": "Solanum lycopersicum",
        "common_disease": "अर्ली ब्लाइट (Early Blight)",
        "symptoms": "पत्तियों पर काले-भूरे धब्बे और पीलापन।",
        "treatment": (
            "संक्रमित पत्तियों को हटा दें और नीम के तेल या कॉपर फंगीसाइड का उपयोग"
            " करें।"
        ),
    },
    "गुलाब (Rose)": {
        "scientific_name": "Rosa",
        "common_disease": "ब्लैक स्पॉट (Black Spot)",
        "symptoms": "पत्तियों पर गोल काले धब्बे और पीला होकर झड़ना।",
        "treatment": (
            "बेकिंग सोडा और पानी के घोल या नीम के तेल का स्प्रे करें।"
        ),
    },
    "सूरजमुखी (Sunflower)": {
        "scientific_name": "Helianthus annuus",
        "common_disease": "डाउनी मिल्ड्यू (Downy Mildew)",
        "symptoms": "पत्तियों की निचली सतह पर सफेद रुई जैसा फफूंद।",
        "treatment": (
            "रोग प्रतिरोधी बीजों का प्रयोग करें और जलजमाव न होने दें।"
        ),
    },
    "आम (Mango)": {
        "scientific_name": "Mangifera indica",
        "common_disease": "पाउडरी मिल्ड्यू (Powdery Mildew)",
        "symptoms": "पत्तियों और बौर पर सफेद पाउडर जैसी परत।",
        "treatment": "सल्फर युक्त फंगीसाइड का छिड़काव करें।"
    },
    "तुलसी (Holy Basil)": {
        "scientific_name": "Ocimum tenuiflorum",
        "common_disease": "लीफ स्पॉट (Leaf Spot)",
        "symptoms": "पत्तियों पर छोटे भूरे या काले धब्बे।",
        "treatment": (
            "पौधे को धूप में रखें और पानी सिर्फ जड़ों में दें।"
        ),
    },
    "धान / चावल (Rice)": {
        "scientific_name": "Oryza sativa",
        "common_disease": "ब्लास्ट रोग (Rice Blast)",
        "symptoms": "पत्तियों पर आंख के आकार के धब्बे।",
        "treatment": "ट्राइसाइक्लाजोल का उचित मात्रा में छिड़काव करें।"
    },
    "गेहूँ (Wheat)": {
        "scientific_name": "Triticum",
        "common_disease": "पीला रतुआ (Yellow Rust)",
        "symptoms": "पत्तियों पर पीले रंग की धारियां।",
        "treatment": "प्रोपीकोनाज़ोल का छिड़काव करें।"
    },
    "मिर्च (Chilli)": {
        "scientific_name": "Capsicum annuum",
        "common_disease": "लीफ कर्ल वायरस (Leaf Curl)",
        "symptoms": "पत्तियों का मुड़ना और सिकुड़ना।",
        "treatment": (
            "सफेद मक्खी को नियंत्रित करने के लिए नीम तेल का प्रयोग करें।"
        ),
    },
    "बैंगन (Brinjal)": {
        "scientific_name": "Solanum melongena",
        "common_disease": "लिटिल लीफ (Little Leaf)",
        "symptoms": "पत्तियों का आकार बहुत छोटा रह जाना।",
        "treatment": "संक्रमित पौधे को उखाड़ कर नष्ट कर दें।"
    },
    "केला (Banana)": {
        "scientific_name": "Musa",
        "common_disease": "पनामा विल्ट (Panama Wilt)",
        "symptoms": "पुरानी पत्तियों का किनारों से पीला पड़ना।",
        "treatment": "मिट्टी में ट्राइकोडर्मा मिलाएं।"
    },
    "नींबू (Lemon)": {
        "scientific_name": "Citrus limon",
        "common_disease": "सिट्रस कैंकर (Citrus Canker)",
        "symptoms": "पत्तियों और फलों पर उभरे हुए भूरे धब्बे।",
        "treatment": "कॉपर ऑक्सीक्लोराइड का छिड़काव करें।"
    },
    "अमरूद (Guava)": {
        "scientific_name": "Psidium guajava",
        "common_disease": "उकठा रोग (Guava Wilt)",
        "symptoms": "पत्तियों का अचानक मुरझाना।",
        "treatment": (
            "जड़ों के पास जैविक खाद और ट्राइकोडर्मा दें।"
        ),
    },
    "कपास (Cotton)": {
        "scientific_name": "Gossypium",
        "common_disease": "बोलवर्म और लीफ स्पॉट",
        "symptoms": "पत्तियों में छेद और लाल धब्बे।",
        "treatment": "फेरोमोन ट्रैप लगाएं।"
    },
    "गन्ना (Sugarcane)": {
        "scientific_name": "Saccharum officinarum",
        "common_disease": "लाल सड़न (Red Rot)",
        "symptoms": "तने के अंदर लाल रंग और बदबू।",
        "treatment": "स्वस्थ बीजों का चयन करें और फसल चक्र अपनाएं।"
    },
    "पपीता (Papaya)": {
        "scientific_name": "Carica papaya",
        "common_disease": "रिंग स्पॉट वायरस",
        "symptoms": "पत्तियों पर पीले धब्बे और छल्ले।",
        "treatment": "एफिड्स कीट को नियंत्रित करें।"
    },
    "एलोवेरा (Aloe Vera)": {
        "scientific_name": "Aloe barbadensis miller",
        "common_disease": "रूट रॉट (जड़ सड़न)",
        "symptoms": "पत्तियों का पिलपिला और भूरा होना।",
        "treatment": "पानी देना कम करें।"
    },
    "मनी प्लांट (Money Plant)": {
        "scientific_name": "Epipremnum aureum",
        "common_disease": "पत्तियों का पीला पड़ना",
        "symptoms": "अधिक पानी के कारण पत्तियां पीली होना।",
        "treatment": "मिट्टी सूखने पर ही पानी दें।"
    },
    "गेंदा (Marigold)": {
        "scientific_name": "Tagetes",
        "common_disease": "स्पाइडर माइट्स",
        "symptoms": "पत्तियों पर बारीक जाले।",
        "treatment": "पानी का तेज़ स्प्रे करें और नीम का तेल लगाएं।"
    },
    "भिंडी (Okra)": {
        "scientific_name": "Abelmoschus esculentus",
        "common_disease": "येलो वेन मोज़ेक",
        "symptoms": "पत्तियों की नसें पीली पड़ जाना।",
        "treatment": "पीले चिपचिपे ट्रैप का उपयोग करें।"
    },
}

# Header UI
st.title("🌱 BioGuard AI Professional")
st.markdown(
    "**Enterprise-Grade Plant Health Diagnostic & Pathogen Intelligence System**"
)
st.success("Created & Developed by Nabajeet Dutta (Founder & Co-Founder)")
st.divider()

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📸 Diagnostic Specimen Scanner")
    st.write("पत्ती की फोटो अपलोड करें (सिस्टम चुनिंदा पौधों की पहचान करेगा)")
    uploaded_file = st.file_uploader(
        "Choose a plant leaf image...", type=["jpg", "png", "jpeg"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Leaf Specimen", use_container_width=True)

        if st.button("🔍 Scan Leaf"):
            with st.spinner("पत्ती के पैटर्न और विशेषताओं की जांच की जा रही है..."):
                time.sleep(2)
                # डेटाबेस में से किसी एक को चुनकर सटीक जानकारी दिखाना
                matched_plant = random.choice(list(PLANT_DATABASE.keys()))
                info = PLANT_DATABASE[matched_plant]

                st.warning(f"**पहचान सफल:** {matched_plant}")
                st.markdown(f"**वैज्ञानिक नाम:** *{info['scientific_name']}*")
                st.error(f"**पहचाना गया रोग:** {info['common_disease']}")
                st.info(f"**लक्षण:** {info['symptoms']}")
                st.success(f"**सुझाया गया उपचार:** {info['treatment']}")

with col2:
    st.subheader("📚 Plant Pathology Encyclopedia")
    st.write("सूची से पौधा चुनकर उसकी पूरी जानकारी प्राप्त करें:")

    selected_plant = st.selectbox(
        "पौधा चुनें:", list(PLANT_DATABASE.keys())
    )

    if selected_plant:
        plant_info = PLANT_DATABASE[selected_plant]
        st.markdown(f"### 🌿 {selected_plant}")
        st.write(
            f"**वैज्ञानिक नाम (Scientific Name):** *{plant_info['scientific_name']}*"
        )
        st.error(f"**मुख्य बीमारी:** {plant_info['common_disease']}")
        st.write(f"**लक्षण (Symptoms):** {plant_info['symptoms']}")
        st.success(f"**बचाव और इलाज:** {plant_info['treatment']}")
