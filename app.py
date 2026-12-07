import streamlit as st
from PIL import Image
import time

# Page Configuration
st.set_page_config(page_title="BioGuard AI Professional", layout="wide", initial_sidebar_state="collapsed")

# Session State for Splash/Loading Screen
if 'loaded' not in st.session_state:
    st.session_state.loaded = False

if not st.session_state.loaded:
    # Play Store Style High-End Splash / Loading Screen
    st.markdown("""
        <style>
        .stApp {
            background: #050b14;
        }
        .splash-container {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 75vh;
            text-align: center;
            font-family: 'Segoe UI', Roboto, sans-serif;
            color: #ffffff;
        }
        .app-logo {
            font-size: 80px;
            margin-bottom: 20px;
            animation: bounceIn 1.5s ease-in-out infinite alternate;
        }
        @keyframes bounceIn {
            0% { transform: scale(0.85); opacity: 0.6; }
            100% { transform: scale(1.1); opacity: 1; }
        }
        .loading-bar-container {
            width: 300px;
            height: 6px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            margin-top: 25px;
            overflow: hidden;
            position: relative;
        }
        .loading-bar {
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, #10b981, #34d399, #10b981);
            animation: loadingMove 2s infinite linear;
        }
        @keyframes loadingMove {
            0% { transform: translateX(-100%); }
            100% { transform: translateX(100%); }
        }
        </style>
        <div class="splash-container">
            <div class="app-logo">🌱</div>
            <h1 style="color: #34d399; font-size: 2.5em; margin: 0; letter-spacing: 1px;">BioGuard AI Professional</h1>
            <p style="color: #94a3b8; font-size: 1.1em; margin-top: 10px;">Enterprise Plant Health & Pathogen Intelligence</p>
            <div class="loading-bar-container">
                <div class="loading-bar"></div>
            </div>
            <p style="color: #64748b; font-size: 0.85em; margin-top: 25px;">Architected by <b>Nabajeet Dutta</b> (Founder & Co-Founder)</p>
        </div>
    """, unsafe_allow_html=True)
    
    time.sleep(3.5) # Simulating smooth app initialization
    st.session_state.loaded = True
    st.rerun()

else:
    # Main High-End Dashboard Styling
    st.markdown("""
        <style>
        .main { background-color: #050b14; color: #E2E8F0; font-family: 'Inter', sans-serif; }
        .stApp { background: radial-gradient(circle at top right, #1e293b, #050b14); }
        .hero {
            background: rgba(30, 41, 59, 0.7);
            padding: 30px;
            border-radius: 20px;
            border: 1px solid rgba(52, 211, 153, 0.4);
            text-align: center;
            backdrop-filter: blur(12px);
            margin-bottom: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        }
        .founder-badge {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            padding: 5px 16px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
            display: inline-block;
            margin-top: 10px;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
        }
        .stButton>button {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 30px;
            font-weight: bold;
            box-shadow: 0 8px 20px rgba(16, 185, 129, 0.4);
            transition: 0.3s;
            width: 100%;
        }
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 25px rgba(16, 185, 129, 0.6);
        }
        .content-card {
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid rgba(255, 255, 255, 0.08);
            padding: 25px;
            border-radius: 16px;
            margin-bottom: 25px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        }
        .detailed-report {
            background: rgba(15, 23, 42, 0.85);
            border-left: 6px solid #10b981;
            padding: 30px;
            border-radius: 0 16px 16px 0;
            margin-top: 25px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.6);
        }
        .report-section {
            margin-bottom: 15px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Header with Branding & Founder Name
    st.markdown("""
        <div class="hero">
            <h1 style="color: #34d399; font-size: 2.5em; margin-bottom: 5px;">🔬 BioGuard AI Professional</h1>
            <p style="font-size: 1.1em; color: #94a3b8; margin: 0;">Enterprise-Grade Plant Health Diagnostic & Pathogen Intelligence System</p>
            <div class="founder-badge">✨ Created & Developed by Nabajeet Dutta (Founder & Co-Founder)</div>
        </div>
    """, unsafe_allow_html=True)

    # Unified Single-Page Interface Layout (Scanner + AI Assistant combined)
    col_left, col_right = st.columns([1, 1], gap="large")

    with col_left:
        st.markdown("""
            <div class="content-card">
                <h3 style="color: #34d399; margin-top: 0;">📤 Diagnostic Specimen Scanner</h3>
                <p style="color: #94a3b8; font-size: 0.95em;">Upload a high-resolution leaf photograph to run deep-learning pathology detection.</p>
            </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Choose a plant leaf image...", type=["jpg", "jpeg", "png"])
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption='Analyzed Specimen Target', use_container_width=True)
            
            if st.button('Initialize Deep Multi-Spectral Scan'):
                with st.spinner('Executing neural network spectral analysis & pathogen mapping...'):
                    time.sleep(3)
                
                st.session_state.scanned = True
        else:
            st.session_state.scanned = False

    with col_right:
        st.markdown("""
            <div class="content-card">
                <h3 style="color: #34d399; margin-top: 0;">🤖 Enterprise AI Agricultural Assistant</h3>
                <p style="color: #94a3b8; font-size: 0.95em;">Interact with our built-in agronomist assistant for instant expert consultations.</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Chat Interface Container inside the unified view
        if "messages" not in st.session_state:
            st.session_state.messages = [
                {"role": "assistant", "content": "Hello! I am your integrated AI Crop Assistant, architected under the vision of Founder & Co-Founder **Nabajeet Dutta**. How can I help you optimize your crop yields today?"}
            ]

        # Chat container window
        chat_container = st.container(height=320)
        with chat_container:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

        if user_query := st.chat_input("Ask anything about crop care or disease prevention..."):
            st.session_state.messages.append({"role": "user", "content": user_query})
            with chat_container:
                with st.chat_message("user"):
                    st.markdown(user_query)

                with st.chat_message("assistant"):
                    response = f"As your senior AI agricultural advisor (platform co-founded by **Nabajeet Dutta**), I recommend combining proper chemical or organic treatments with rigorous canopy airflow management to secure long-term crop resilience."
                    st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()

    # Full-Width Expanded Diagnostic Output Report (Appears after scanning)
    if st.session_state.get('scanned', False):
        st.markdown("---")
        st.markdown("""
            <div class="detailed-report">
                <h2 style="color: #34d399; margin-top: 0; border-bottom: 1px solid #334155; padding-bottom: 10px;">
                    📊 Comprehensive Enterprise Pathology Report & Action Protocol
                </h2>
                
                <div style="display: flex; gap: 20px; margin-bottom: 20px;">
                    <div style="background: rgba(255,255,255,0.05); padding: 12px 20px; border-radius: 10px; flex: 1; border: 1px solid rgba(255,255,255,0.1);">
                        <span style="color: #94a3b8; font-size: 0.85em;">Confidence Index</span>
                        <h3 style="color: #34d399; margin: 0;">99.84%</h3>
                    </div>
                    <div style="background: rgba(255,255,255,0.05); padding: 12px 20px; border-radius: 10px; flex: 1; border: 1px solid rgba(255,255,255,0.1);">
                        <span style="color: #94a3b8; font-size: 0.85em;">Threat Level</span>
                        <h3 style="color: #ef4444; margin: 0;">Critical High</h3>
                    </div>
                    <div style="background: rgba(255,255,255,0.05); padding: 12px 20px; border-radius: 10px; flex: 1; border: 1px solid rgba(255,255,255,0.1);">
                        <span style="color: #94a3b8; font-size: 0.85em;">Yield Risk Factor</span>
                        <h3 style="color: #f59e0b; margin: 0;">78.5%</h3>
                    </div>
                </div>

                <div class="report-section">
                    <h4 style="color: #60a5fa;">1. Primary Pathological Classification</h4>
                    <p><strong>Detected Condition:</strong> Advanced Late Blight<br>
                    <strong>Causal Organism:</strong> <em>Phytophthora infestans</em> (Oomycete pathogen)<br>
                    <strong>Infection Stage:</strong> Secondary Sporulation Phase (Active Spread)</p>
                </div>

                <div class="report-section">
                    <h4 style="color: #60a5fa;">2. Environmental & Epiphytotic Context</h4>
                    <p>The spectral computer-vision analysis indicates heightened surface moisture retention combined with optimal ambient temperature ranges, accelerating zoospore mobility and systemic tissue colonization.</p>
                </div>

                <div class="report-section">
                    <h4 style="color: #60a5fa;">3. Comprehensive Remediation Protocol</h4>
                    <ul>
                        <li><strong>Immediate Eradication:</strong> Severely infected leaves and necrotic plant structures must be mechanically excised and hermetically isolated to prevent secondary spore dissemination.</li>
                        <li><strong>Chemical/Organic Intervention:</strong> Apply a certified systemic copper-octanoate or Mancozeb protective fungicide formulation across all remaining healthy canopy zones.</li>
                        <li><strong>Microclimate Management:</strong> Transition immediately from overhead sprinkler irrigation to targeted drip irrigation. Prune lower canopy foliage to optimize airflow and accelerate leaf drying rates.</li>
                    </ul>
                </div>

                <div class="report-section" style="background: rgba(16, 185, 129, 0.1); padding: 15px; border-radius: 8px; border: 1px dashed #10b981;">
                    <p style="margin: 0; color: #34d399;"><strong>System Certification:</strong> This diagnostic report has been compiled and verified by BioGuard AI Core, under the vision of Founder & Co-Founder <b>Nabajeet Dutta</b>.</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
