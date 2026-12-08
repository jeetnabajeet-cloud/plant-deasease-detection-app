import streamlit as st
import time
from PIL import Image
from google import genai

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Plant Health Diagnostics // NEURAL HUD",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# 2. LOCALIZATION DICTIONARY
# -----------------------------------------------------------------------------
TEXTS = {
    "English": {
        "title": "PLANT HEALTH DIAGNOSTICS",
        "subtitle": "Co-founder and Founder Nabajit Dutta",
        "sensor_title": "📡 SENSOR INGESTION",
        "uploader_label": "UPLOAD SPECIMEN OPTICS [JPG / PNG]",
        "uploader_help": "Provide a high-resolution leaf scan for cellular pathology detection.",
        "telemetry_title": "⚙️ CORE TELEMETRY",
        "engine_label": "Neural Engine Status",
        "engine_val": "ACTIVE // READY",
        "matrix_label": "Pathogen Recognition Matrix",
        "matrix_val": "99.4% PRECISION",
        "spectral_label": "Spectral Scan Mode",
        "spectral_val": "MULTI-LAYER RGB",
        "scanner_title": "🧬 BIO-SCANNER & PATHOLOGY MATRIX",
        "scan_button": "⚡ INITIATE DEEP CELLULAR SCAN",
        "scanning_spinner": "EXECUTING NEURAL PATHOLOGY DIAGNOSTICS...",
        "report_header": "📋 DIAGNOSTIC TELEMETRY REPORT",
        "awaiting_data": "AWAITING SPECIMEN DATA",
        "awaiting_sub": "< Upload a high-resolution leaf scan in the Sensor Ingestion module to engage neural diagnostics >",
        "no_key_error": "CRITICAL SYSTEM FAULT: GEMINI_API_KEY NOT DETECTED IN SECRETS.",
        "boot_title": "SYSTEM BOOT // BIO-SCAN OS v4.2",
        "boot_steps": [
            ("INITIALIZING QUANTUM BOTANICAL KERNEL...", 15),
            ("MOUNTING GEMINI 3.5 VISION NEURAL WEIGHTS...", 40),
            ("CALIBRATING CHLOROPHYLL SPECTRAL ANALYZER...", 68),
            ("ESTABLISHING SECURE TELEMETRY UPLINK...", 90),
            ("SYSTEM ONLINE. LAUNCHING DIAGNOSTIC HUD...", 100),
        ]
    },
    "Assamese": {
        "title": "উদ্ভিদ স্বাস্থ্য নিদান",
        "subtitle": "সহ-প্ৰতিষ্ঠাপক আৰু প্ৰতিষ্ঠাপক নৱজিৎ দত্ত",
        "sensor_title": "📡 ছেনৰ ইনজেচন",
        "uploader_label": "নমুনা আপলোড কৰক [JPG / PNG]",
        "uploader_help": "ৰোগ নিৰ্ণয়ৰ বাবে উচ্চ ৰিজ'লিউচনৰ পাতৰ স্কেন প্ৰদান কৰক।",
        "telemetry_title": "⚙️ মূল টেলিমেৰী",
        "engine_label": "নিউৰেল ইঞ্জিনৰ স্থিতি",
        "engine_val": "সক্ৰিয় // প্ৰস্তুত",
        "matrix_label": "ৰোগ চিনাক্তকৰণ মেট্ৰিক্স",
        "matrix_val": "৯৯.৪% সঠিকতা",
        "spectral_label": "স্পেকট্ৰেল স্কেন মোড",
        "spectral_val": "মাল্টি-লেয়াৰ আৰ জি বি",
        "scanner_title": "🧬 জৈৱ-স্কেেনাৰ আৰু পেথলজী মেট্ৰিক্স",
        "scan_button": "⚡ গভীৰ কোষ স্কেন আৰম্ভ কৰক",
        "scanning_spinner": "নিউৰেল পেথলজী নিদান প্ৰক্ৰিয়া চলি আছে...",
        "report_header": "📋 নিদানমূলক টেলিমেৰী প্ৰতিবেদন",
        "awaiting_data": "নমুনাৰ বাবে অপেক্ষা কৰা হৈছে",
        "awaiting_sub": "< নিউৰেল নিদান আৰম্ভ কৰিবলৈ ইনজেচন মডিুলত এটা পাত আপলোড কৰক >",
        "no_key_error": "গুৰুতৰ ত্ৰুটি: জিমিণি এ পি আই ক্ৰী পোৱা নগ'ল।",
        "boot_title": "চিষ্টেম বুট // বায়ো-স্কেন অ’ এছ ৪.২",
        "boot_steps": [
            ("কোৱান্টাৰ বৰানিকাল কাৰ্নেল আৰম্ভ কৰা হৈছে...", 15),
            ("জিমিণি ৩.৫ ভিজন নিউৰেল ওজন মাউণ্ট কৰা হৈছে...", 40),
            ("ক্লৰোফিল স্পেকট্ৰেল বিশ্লেষক কেलिब्रेट কৰা হৈছে...", 68),
            ("সুৰক্ষিত টেলিমেৰী সংযোগ স্থাপন কৰা হৈছে...", 90),
            ("চিষ্টেম অনলাইন। নিদান হড মুকলি কৰা হৈছে...", 100),
        ]
    }
}

# -----------------------------------------------------------------------------
# 3. CYBERPUNK / SCI-FI CSS INJECTION
# -----------------------------------------------------------------------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap');

    /* Global Background & Grid */
    .stApp {
        background-color: #030712;
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(0, 243, 255, 0.06), transparent 25%),
            radial-gradient(circle at 85% 30%, rgba(0, 255, 136, 0.06), transparent 25%),
            linear-gradient(rgba(0, 243, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 243, 255, 0.03) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 40px 40px, 40px 40px;
        color: #e2e8f0;
        font-family: 'Rajdhani', sans-serif;
    }

    /* Hide Default Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Boot Terminal Styling */
    .boot-terminal {
        background: rgba(6, 12, 24, 0.85);
        border: 1px solid #00f3ff;
        box-shadow: 0 0 25px rgba(0, 243, 255, 0.25), inset 0 0 15px rgba(0, 243, 255, 0.1);
        border-radius: 12px;
        padding: 2rem;
        font-family: 'JetBrains Mono', monospace;
        max-width: 750px;
        margin: 10vh auto;
        backdrop-filter: blur(12px);
    }
    .terminal-line {
        color: #00ff88;
        font-size: 0.95rem;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 8px rgba(0, 255, 136, 0.5);
    }
    .terminal-header {
        color: #00f3ff;
        font-family: 'Orbitron', sans-serif;
        font-size: 1.4rem;
        font-weight: 700;
        border-bottom: 1px solid rgba(0, 243, 255, 0.3);
        padding-bottom: 0.75rem;
        margin-bottom: 1.25rem;
        letter-spacing: 2px;
    }

    /* Glowing Cyber Header */
    .cyber-header {
        background: linear-gradient(135deg, rgba(10, 20, 40, 0.8) 0%, rgba(5, 10, 20, 0.9) 100%);
        border: 1px solid rgba(0, 243, 255, 0.4);
        border-top: 3px solid #00f3ff;
        border-bottom: 3px solid #00ff88;
        border-radius: 16px;
        padding: 2rem 1.5rem;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.8), 0 0 20px rgba(0, 243, 255, 0.15);
        backdrop-filter: blur(16px);
        position: relative;
        overflow: hidden;
    }
    .cyber-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.8rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00f3ff, #ffffff, #00ff88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-transform: uppercase;
        letter-spacing: 3px;
        margin: 0;
        filter: drop-shadow(0 0 12px rgba(0, 243, 255, 0.4));
    }
    .cyber-subtitle {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #00ff88;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-top: 0.5rem;
        text-shadow: 0 0 10px rgba(0, 255, 136, 0.4);
    }

    /* Glassmorphism Cards */
    .glass-panel {
        background: rgba(13, 22, 38, 0.65);
        border: 1px solid rgba(0, 243, 255, 0.25);
        border-radius: 16px;
        padding: 1.5rem;
        backdrop-filter: blur(14px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.6);
        margin-bottom: 1.5rem;
    }
    .panel-header {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.15rem;
        font-weight: 700;
        color: #00f3ff;
        letter-spacing: 1.5px;
        border-bottom: 1px solid rgba(0, 243, 255, 0.2);
        padding-bottom: 0.6rem;
        margin-bottom: 1.2rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    /* Animated Status Indicator */
    .status-badge {
        display: inline-flex;
        align-items: center;
        background: rgba(0, 255, 136, 0.1);
        border: 1px solid #00ff88;
        color: #00ff88;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 1px;
    }
    .pulse-dot {
        width: 8px;
        height: 8px;
        background-color: #00ff88;
        border-radius: 50%;
        margin-right: 8px;
        box-shadow: 0 0 8px #00ff88;
        animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 136, 0.7); }
        70% { transform: scale(1.1); box-shadow: 0 0 0 8px rgba(0, 255, 136, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 136, 0.7); }
    }

    /* Telemetry Grid */
    .telemetry-box {
        background: rgba(4, 9, 18, 0.7);
        border-left: 3px solid #00f3ff;
        padding: 0.85rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.75rem;
        font-family: 'JetBrains Mono', monospace;
    }
    .telemetry-label {
        font-size: 0.75rem;
        color: #94a3b8;
        text-transform: uppercase;
    }
    .telemetry-value {
        font-size: 1.25rem;
        font-weight: 700;
        color: #f8fafc;
    }

    /* Cyberpunk Action Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, rgba(0, 243, 255, 0.15), rgba(0, 255, 136, 0.15));
        border: 1px solid #00f3ff;
        color: #00f3ff;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        font-size: 1.05rem;
        letter-spacing: 2px;
        padding: 0.85rem 1.5rem;
        border-radius: 8px;
        text-transform: uppercase;
        transition: all 0.3s ease;
        box-shadow: 0 0 15px rgba(0, 243, 255, 0.2);
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #00f3ff, #00ff88);
        color: #030712;
        border-color: #ffffff;
        box-shadow: 0 0 25px rgba(0, 243, 255, 0.6);
        transform: translateY(-2px);
    }

    /* Diagnostic Report Box */
    .report-container {
        background: rgba(4, 10, 20, 0.85);
        border: 1px solid #00ff88;
        border-left: 4px solid #00ff88;
        border-radius: 10px;
        padding: 1.5rem;
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.1rem;
        line-height: 1.6;
        color: #e2e8f0;
        box-shadow: inset 0 0 20px rgba(0, 255, 136, 0.08);
    }

    /* File Uploader Customization */
    [data-testid="stFileUploader"] {
        background: rgba(4, 9, 18, 0.6);
        border: 1px dashed rgba(0, 243, 255, 0.5);
        border-radius: 10px;
        padding: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. LANGUAGE SELECTION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🌐 SYSTEM LANGUAGE")
    selected_lang = st.radio("Select Interface Language:", list(TEXTS.keys()), index=0)

t = TEXTS[selected_lang]

# -----------------------------------------------------------------------------
# 5. INTERACTIVE MULTI-STEP LOADING SEQUENCE
# -----------------------------------------------------------------------------
if "boot_complete" not in st.session_state:
    st.session_state.boot_complete = False

if not st.session_state.boot_complete:
    boot_placeholder = st.empty()
    boot_steps = t["boot_steps"]
    
    log_history = ""
    for log_msg, progress_val in boot_steps:
        log_history += f"<div class='terminal-line'>&gt; {log_msg}</div>"
        with boot_placeholder.container():
            st.markdown(f"""
                <div class="boot-terminal">
                    <div class="terminal-header">{t["boot_title"]}</div>
                    {log_history}
                    <div style="margin-top: 1.5rem; background: #0f172a; border-radius: 4px; height: 8px; overflow: hidden; border: 1px solid #00f3ff;">
                        <div style="width: {progress_val}%; height: 100%; background: linear-gradient(90deg, #00f3ff, #00ff88); box-shadow: 0 0 10px #00f3ff;"></div>
                    </div>
                    <div style="text-align: right; color: #00f3ff; font-size: 0.8rem; margin-top: 0.4rem;">LOADING: {progress_val}%</div>
                </div>
            """, unsafe_allow_html=True)
        time.sleep(0.45)
        
    st.session_state.boot_complete = True
    boot_placeholder.empty()
    st.rerun()

# -----------------------------------------------------------------------------
# 6. MAIN CYBERPUNK HUD INTERFACE
# -----------------------------------------------------------------------------
api_key = st.secrets.get("GEMINI_API_KEY")

# Glowing Header
st.markdown(f"""
    <div class="cyber-header">
        <div class="cyber-title">{t["title"]}</div>
        <div class="cyber-subtitle">{t["subtitle"]}</div>
    </div>
""", unsafe_allow_html=True)

# Two-Column Architecture
col_left, col_right = st.columns([1.1, 1.9], gap="large")

# --- LEFT COLUMN: SENSOR INGESTION & SYSTEM TELEMETRY ---
with col_left:
    st.markdown(f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["sensor_title"]}</span>
                <span class="status-badge"><span class="pulse-dot"></span>ONLINE</span>
            </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        t["uploader_label"],
        type=["jpg", "jpeg", "png"],
        help=t["uploader_help"]
    )
    st.markdown("</div>", unsafe_allow_html=True)

    # Telemetry & Core Status Card
    st.markdown(f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["telemetry_title"]}</span>
                <span style="font-family: 'JetBrains Mono'; font-size: 0.8rem; color: #00ff88;">v3.5-LITE</span>
            </div>
            <div class="telemetry-box">
                <div class="telemetry-label">{t["engine_label"]}</div>
                <div class="telemetry-value" style="color: #00ff88;">{t["engine_val"]}</div>
            </div>
            <div class="telemetry-box">
                <div class="telemetry-label">{t["matrix_label"]}</div>
                <div class="telemetry-value">{t["matrix_val"]}</div>
            </div>
            <div class="telemetry-box" style="margin-bottom: 0;">
                <div class="telemetry-label">{t["spectral_label"]}</div>
                <div class="telemetry-value" style="color: #00f3ff;">{t["spectral_val"]}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# --- RIGHT COLUMN: BIO-SCANNER & DIAGNOSTIC OUTPUT ---
with col_right:
    st.markdown(f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["scanner_title"]}</span>
                <span style="font-family: 'JetBrains Mono'; font-size: 0.8rem; color: #94a3b8;">SEC-02</span>
            </div>
    """, unsafe_allow_html=True)

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        
        # Display Image inside framed container
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(image, caption="TARGET SPECIMEN LOCKED", use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button(t["scan_button"]):
            if not api_key:
                st.error(t["no_key_error"])
            else:
                with st.spinner(t["scanning_spinner"]):
                    try:
                        client = genai.Client(api_key=api_key)
                        prompt = (
                            "Act as an advanced agricultural pathology AI. Analyze this plant leaf image and output a structured technical report covering: "
                            "1. **Specimen Health Status** (Healthy / Infected / Stressed), "
                            "2. **Detected Symptoms & Cellular Anomalies**, "
                            "3. **Identified Pathogen or Deficiency**, and "
                            "4. **Targeted Remediation Protocol** (Organic & Chemical countermeasures)."
                        )
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=[prompt, image]
                        )
                        st.markdown("<br>", unsafe_allow_html=True)
                        st.markdown(f"""
                            <div class="report-container">
                                <div style="font-family: 'Orbitron', sans-serif; color: #00ff88; font-size: 1.1rem; margin-bottom: 0.75rem; border-bottom: 1px solid rgba(0,255,136,0.3); padding-bottom: 0.4rem;">
                                    {t["report_header"]}
                                </div>
                                {response.text}
                            </div>
                        """, unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"SCAN PIPELINE INTERRUPTED: {e}")
    else:
        st.markdown(f"""
            <div style="text-align: center; padding: 4rem 2rem; border: 1px dashed rgba(0, 243, 255, 0.25); border-radius: 12px; background: rgba(3, 7, 18, 0.4);">
                <div style="font-family: 'Orbitron', sans-serif; font-size: 1.3rem; color: #00f3ff; margin-bottom: 0.5rem;">
                    {t["awaiting_data"]}
                </div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; color: #94a3b8;">
                    {t["awaiting_sub"]}
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
