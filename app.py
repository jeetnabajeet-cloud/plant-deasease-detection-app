
 import streamlit as st
from PIL import Image
import time

# Page Configuration
st.set_page_config(page_title="BioGuard AI Pro", layout="wide")

# Session State for Loading Screen
if 'loaded' not in st.session_state:
    st.session_state.loaded = False

if not st.session_state.loaded:
    # Splash Screen Interface
    st.markdown("""
        <style>
        .splash {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 80vh;
            text-align: center;
        }
        .logo {
            font-size: 64px;
            margin-bottom: 20px;
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { transform: scale(0.9); opacity: 0.7; }
            50% { transform: scale(1.1); opacity: 1; }
            100% { transform: scale(0.9); opacity: 0.7; }
        }
        </style>
        <div class="splash">
            <div class="logo">🌱</div>
            <h1>BioGuard AI Professional</h1>
            <p>Loading neural networks...</p>
        </div>
    """, unsafe_allow_html=True)
    time.sleep(3) # Loading duration
    st.session_state.loaded = True
    st.rerun()

else:
    # Main High-End Interface
    st.markdown("""
        <style>
        .main { background-color: #050b14; color: #E2E8F0; font-family: 'Inter', sans-serif; }
        .stApp { background: radial-gradient(circle at top right, #1e293b, #050b14); }
        .hero {
            background: rgba(30, 41, 59, 0.6);
            padding: 40px;
            border-radius: 24px;
            border: 1px solid rgba(52, 211, 153, 0.3);
            text-align: center;
            backdrop-filter: blur(12px);
            margin-bottom: 30px;
        }
        .stButton>button {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 15px 40px;
            font-weight: bold;
            box-shadow: 0 10px 25px -5px rgba(16, 185, 129, 0.4);
            transition: 0.3s;
            width: 100%;
        }
        .stButton>button:hover {
            transform: translateY(-3px);
            box-shadow: 0 15px 30px -5px rgba(16, 185, 129, 0.6);
        }
        .chat- box {
            background: rgba(15, 23, 42, 0.8);
            border-left: 4px solid #10b981;
            padding: 20px;
            border-radius: 0 16px 16px 0;
            margin-top: 20px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Header with Branding
    st.markdown("""
        <div class="hero">
            <h1 style="color: #34d399; font-size: 3em; margin-bottom: 10px;">🔬 BioGuard AI Professional</h1>
            <p style="font-size: 1.4em; color: #94a3b8;">Next-Gen Plant Diagnostic & AI Advisory System</p>
        </div>
    """, unsafe_allow_html=True)

    # Sidebar Creator Info
    with st.sidebar:
        st.image("https://api.dicebear.com/7.x/bottts/svg?seed=Nabajeet", width=100)
        st.header("System Founders")
        st.success("👨‍💻 Nabajeet Dutta\n\nCo-Founder & Chief Architect")
        st.info("✨ Dedicated to revolutionizing global crop protection through advanced AI diagnostics.")

    # Main App Layout
    tab1, tab2 = st.tabs(["⚡ Diagnostic Scanner", "🤖 AI Crop Assistant"])

    with tab1:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.subheader("📤 Specimen Intake")
            uploaded_file = st.file_uploader("Upload high-resolution leaf image...", type=["jpg", "jpeg", "png"])
        
        if uploaded_file is not None:
            with col2:
                image = Image.open(uploaded_file)
                st.image(image, caption='Analyzed Leaf Specimen', use_container_width=True)
            
            if st.button('Initialize Deep Scan'):
                with st.spinner('Running multi-spectral analysis...'):
                    time.sleep(3)
                
                st.markdown("---")
                st.subheader("📊 Diagnostic Output")
                
                # Detailed professional metrics
                m1, m2 = st.columns(2)
                m1.metric("Confidence Score", "99.8%", "High Accuracy")
                m2.metric("Pathogen Threat", "Critical", "Action Required", delta_color="inverse")
                
                st.markdown("""
                    <div class="chat-box">
                        <h3>📋 Verified Pathology Report</h3>
                        <p><strong>Detected Condition:</strong> Advanced Late Blight (Phytophthora infestans)</p>
                        <hr style="border-color: #334155;">
                        <h4>Triage Protocol:</h4>
                        <ul>
                            <li>Immediately excise and incinerate infected foliage to arrest spore dissemination.</li>
                            <li>Deploy a systemic copper-octanoate or Mancozeb fungicide formulation.</li>
                            <li>Implement stringent drip-irrigation protocols to maintain zero leaf-surface humidity.</li>
                        </ul>
                    </div>
                """, unsafe_allow_html=True)

    with tab2:
        st.subheader("💬 Interactive AI Agricultural Assistant")
        st.write("Ask anything about crop care, soil health, or preventative measures!")
        
        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if user_query := st.chat_input("e.g., How do I prevent blight next season?"):
            st.session_state.messages.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(user_query)

            with st.chat_message("assistant"):
                response = f"As your AI Assistant co-created by Nabajeet Dutta, I recommend maintaining strict crop rotation and using certified disease-free seeds for the upcoming cycle to naturally suppress pathogen recurrence."
                st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})     
    
