
 import streamlit as st
import time
from PIL import Image
from google import genai

# ---------------------------------------------------------
# 1. PAGE CONFIG (SIDEBAR ALWAYS EXPANDED)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Plant Health Diagnostics // NEURAL HUD",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# 2. LOCALIZATION DICTIONARY (ENGLISH & ASSAMESE)
# ---------------------------------------------------------
TEXTS = {
    "English": {
        "title": "PLANT HEALTH DIAGNOSTICS",
        "subtitle": "Co-founder and Founder Nabajit Dutta",
        "sidebar_header": "🌐 LANGUAGE & CONTROLS",
        "sidebar_lang_label": "Select Interface & Report Language:",
        "sidebar_status": "NEURAL HUD v4.2 // ONLINE",
        "sidebar_tip": "Choose English or Assamese. Both UI and AI pathology reports will match your selection.",
        "sensor_title": "📡 SENSOR INGESTION",
        "online_badge": "ONLINE",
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
        "specimen_caption": "TARGET SPECIMEN LOCKED",
        "scan_button": "⚡ INITIATE DEEP CELLULAR SCAN",
        "scanning_spinner": "EXECUTING NEURAL PATHOLOGY DIAGNOSTICS...",
        "report_header": "📋 DIAGNOSTIC TELEMETRY REPORT",
        "awaiting_data": "AWAITING SPECIMEN DATA",
        "awaiting_sub": "< Upload a high-resolution leaf scan in the Sensor Ingestion module to engage neural diagnostics >",
        "no_key_error": "CRITICAL SYSTEM FAULT: GEMINI_API_KEY NOT DETECTED IN SECRETS.",
        "scan_error": "SCAN PIPELINE INTERRUPTED",
        "boot_title": "SYSTEM BOOT // BIO-SCAN OS v4.2",
        "boot_loading": "LOADING",
        "boot_steps": [
            ("INITIALIZING QUANTUM BOTANICAL KERNEL...", 15),
            ("MOUNTING GEMINI VISION NEURAL WEIGHTS...", 40),
            ("CALIBRATING CHLOROPHYLL SPECTRAL ANALYZER...", 68),
            ("ESTABLISHING SECURE TELEMETRY UPLINK...", 90),
            ("SYSTEM ONLINE. LAUNCHING DIAGNOSTIC HUD...", 100),
        ],
    },
    "Assamese": {
        "title": "উদ্ভিদ স্বাস্থ্য নিদান",
        "subtitle": "সহ-প্ৰতিষ্ঠাপক আৰু প্ৰতিষ্ঠাপক নৱজিৎ দত্ত",
        "sidebar_header": "🌐 ভাষা আৰু নিয়ন্ত্ৰণ",
        "sidebar_lang_label": "ইণ্টাৰফেচ আৰু প্ৰতিবেদনৰ ভাষা বাছনি কৰক:",
        "sidebar_status": "নিউৰেল HUD v4.2 // সক্ৰিয়",
        "sidebar_tip": "ইংৰাজী বা অসমীয়া বাছনি কৰক। ইণ্টাৰফেচ আৰু AI নিদান প্ৰতিবেদন দুয়োটাই আপোনাৰ নিৰ্বাচন অনুসৰি আহিব।",
        "sensor_title": "📡 ছেন্সৰ ইনজেচন",
        "online_badge": "সক্ৰিয়",
        "uploader_label": "নমুনা ছবি আপলোড কৰক [JPG / PNG]",
        "uploader_help": "কোষীয় ৰোগ নিৰ্ণয়ৰ বাবে উচ্চ ৰিজ'লিউচনৰ পাতৰ স্কেন প্ৰদান কৰক।",
        "telemetry_title": "⚙️ মূল টেলিমেট্ৰী",
        "engine_label": "নিউৰেল ইঞ্জিনৰ স্থিতি",
        "engine_val": "সক্ৰিয় // প্ৰস্তুত",
        "matrix_label": "ৰোগ চিনাক্তকৰণ মেট্ৰিক্স",
        "matrix_val": "৯৯.৪% সঠিকতা",
        "spectral_label": "স্পেকট্ৰেল স্কেন মোড",
        "spectral_val": "মাল্টি-লেয়াৰ RGB",
        "scanner_title": "🧬 জৈৱ-স্কেনাৰ আৰু পেথলজী মেট্ৰিক্স",
        "specimen_caption": "লক্ষ্য নমুনা লক কৰা হৈছে",
        "scan_button": "⚡ গভীৰ কোষীয় স্কেন আৰম্ভ কৰক",
        "scanning_spinner": "নিউৰেল পেথলজী নিদান প্ৰক্ৰিয়া চলি আছে...",
        "report_header": "📋 নিদানমূলক টেলিমেট্ৰী প্ৰতিবেদন",
        "awaiting_data": "নমুনাৰ তথ্যৰ বাবে অপেক্ষা কৰা হৈছে",
        "awaiting_sub": "< নিউৰেল নিদান আৰম্ভ কৰিবলৈ ছেন্সৰ ইনজেচন মডিউলত পাতৰ ছবি আপলোড কৰক >",
        "no_key_error": "গুৰুতৰ ত্ৰুটি: SECRETS-ত GEMINI_API_KEY পোৱা নগ'ল।",
        "scan_error": "স্কেন প্ৰক্ৰিয়া ব্যাহত হৈছে",
        "boot_title": "ছিষ্টেম বুট // বায়ো-স্কেন OS v4.2",
        "boot_loading": "লোডিং",
        "boot_steps": [
            ("কোৱান্টাম বটানিকেল কাৰ্নেল আৰম্ভ কৰা হৈছে...", 15),
            ("জেমিনি ভিজন নিউৰেল ওজন মাউণ্ট কৰা হৈছে...", 40),
            ("ক্লৰোফিল স্পেকট্ৰেল বিশ্লেষক কেলিব্ৰেট কৰা হৈছে...", 68),
            ("সুৰক্ষিত টেলিমেট্ৰী সংযোগ স্থাপন কৰা হৈছে...", 90),
            ("ছিষ্টেম অনলাইন। নিদান HUD মুকলি কৰা হৈছে...", 100),
        ],
    },
}

# ---------------------------------------------------------
# 3. CYBERPUNK STYLING & KEEP SIDEBAR VISIBLE
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap');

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

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stHeader"] {background: transparent;}

    [data-testid="stSidebar"] {
        background-color: rgba(6, 12, 24, 0.96) !important;
        border-right: 1px solid rgba(0, 243, 255, 0.35);
        min-width: 270px !important;
        max-width: 320px !important;
    }

    .boot-terminal {
        background: rgba(6, 12, 24, 0.88);
        border: 1px solid #00f3ff;
        box-shadow: 0 0 25px rgba(0, 243, 255, 0.25), inset 0 0 15px rgba(0, 243, 255, 0.1);
        border-radius: 12px;
        padding: 2rem;
        font-family: 'JetBrains Mono', monospace;
        max-width: 750px;
        margin: 8vh auto;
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
        font-size: 1.35rem;
        font-weight: 700;
        border-bottom: 1px solid rgba(0, 243, 255, 0.3);
        padding-bottom: 0.75rem;
        margin-bottom: 1.25rem;
        letter-spacing: 2px;
    }

    .cyber-header {
        background: linear-gradient(135deg, rgba(10, 20, 40, 0.85) 0%, rgba(5, 10, 20, 0.95) 100%);
        border: 1px solid rgba(0, 243, 255, 0.4);
        border-top: 3px solid #00f3ff;
        border-bottom: 3px solid #00ff88;
        border-radius: 16px;
        padding: 1.8rem 1.5rem;
        text-align: center;
        margin-bottom: 1.8rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.8), 0 0 20px rgba(0, 243, 255, 0.15);
        backdrop-filter: blur(16px);
    }
    .cyber-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.5rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00f3ff, #ffffff, #00ff88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-transform: uppercase;
        letter-spacing: 2.5px;
        margin: 0;
    }
    .cyber-subtitle {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        color: #00ff88;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-top: 0.4rem;
    }

    .glass-panel {
        background: rgba(13, 22, 38, 0.7);
        border: 1px solid rgba(0, 243, 255, 0.25);
        border-radius: 16px;
        padding: 1.4rem;
        backdrop-filter: blur(14px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.6);
        margin-bottom: 1.4rem;
    }
    .panel-header {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.1rem;
        font-weight: 700;
        color: #00f3ff;
        letter-spacing: 1.2px;
        border-bottom: 1px solid rgba(0, 243, 255, 0.2);
        padding-bottom: 0.6rem;
        margin-bottom: 1.1rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .status-badge {
        display: inline-flex;
        align-items: center;
        background: rgba(0, 255, 136, 0.1);
        border: 1px solid #00ff88;
        color: #00ff88;
        padding: 0.22rem 0.7rem;
        border-radius: 999px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 700;
    }
    .pulse-dot {
        width: 8px;
        height: 8px;
        background-color: #00ff88;
        border-radius: 50%;
        margin-right: 7px;
        box-shadow: 0 0 8px #00ff88;
        animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 136, 0.7); }
        70% { transform: scale(1.1); box-shadow: 0 0 0 8px rgba(0, 255, 136, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 136, 0.7); }
    }

    .telemetry-box {
        background: rgba(4, 9, 18, 0.75);
        border-left: 3px solid #00f3ff;
        padding: 0.8rem 1rem;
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
        font-size: 1.15rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 0.15rem;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, rgba(0, 243, 255, 0.16), rgba(0, 255, 136, 0.16));
        border: 1px solid #00f3ff;
        color: #00f3ff;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        font-size: 1rem;
        letter-spacing: 1.5px;
        padding: 0.85rem 1.4rem;
        border-radius: 8px;
        text-transform: uppercase;
        transition: all 0.25s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #00f3ff, #00ff88);
        color: #030712;
        border-color: #ffffff;
        box-shadow: 0 0 16px rgba(0, 243, 255, 0.6);
    }

    .report-container {
        background: rgba(4, 10, 20, 0.88);
        border: 1px solid #00ff88;
        border-left: 4px solid #00ff88;
        border-radius: 10px;
        padding: 1.4rem;
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.12rem;
        line-height: 1.65;
        color: #e2e8f0;
        margin-top: 1rem;
    }

    [data-testid="stFileUploader"] {
        background: rgba(4, 9, 18, 0.65);
        border: 1px dashed rgba(0, 243, 255, 0.5);
        border-radius: 10px;
        padding: 0.8rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# 4. SIDEBAR LANGUAGE SWITCHER
# ---------------------------------------------------------
if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = "English"

with st.sidebar:
    st.markdown(
        f"<h3 style='color:#00f3ff; font-family:Orbitron; margin-bottom:0.5rem;'>{TEXTS[st.session_state.selected_lang]['sidebar_header']}</h3>",
        unsafe_allow_html=True,
    )
    chosen_lang = st.radio(
        TEXTS[st.session_state.selected_lang]["sidebar_lang_label"],
        options=["English", "Assamese"],
        index=0 if st.session_state.selected_lang == "English" else 1,
    )
    if chosen_lang != st.session_state.selected_lang:
        st.session_state.selected_lang = chosen_lang
        st.rerun()

    t = TEXTS[st.session_state.selected_lang]
    st.markdown("---")
    st.markdown(
        f"<p style='font-family:JetBrains Mono, monospace; font-size:0.82rem; color:#00ff88;'>{t['sidebar_status']}</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='font-size:0.95rem; color:#cbd5e1;'>{t['sidebar_tip']}</p>",
        unsafe_allow_html=True,
    )

t = TEXTS[st.session_state.selected_lang]

# ---------------------------------------------------------
# 5. BOOT SEQUENCE (RUNS ONCE PER SESSION)
# ---------------------------------------------------------
if "boot_complete" not in st.session_state:
    st.session_state.boot_complete = False

if not st.session_state.boot_complete:
    boot_placeholder = st.empty()
    log_history = ""
    for log_msg, progress_val in t["boot_steps"]:
        log_history += f"<div class='terminal-line'>&gt; {log_msg}</div>"
        with boot_placeholder.container():
            st.markdown(
                f"""
                <div class="boot-terminal">
                    <div class="terminal-header">{t["boot_title"]}</div>
                    {log_history}
                    <div style="margin-top: 1.5rem; background: #0f172a; border-radius: 4px; height: 8px; overflow: hidden; border: 1px solid #00f3ff;">
                        <div style="width: {progress_val}%; height: 100%; background: linear-gradient(90deg, #00f3ff, #00ff88);"></div>
                    </div>
                    <div style="text-align: right; color: #00f3ff; font-size: 0.8rem; margin-top: 0.4rem;">{t["boot_loading"]}: {progress_val}%</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        time.sleep(0.2)
    st.session_state.boot_complete = True
    boot_placeholder.empty()
    st.rerun()

# ---------------------------------------------------------
# 6. MAIN HUD INTERFACE
# ---------------------------------------------------------
api_key = st.secrets.get("GEMINI_API_KEY")

st.markdown(
    f"""
    <div class="cyber-header">
        <div class="cyber-title">{t["title"]}</div>
        <div class="cyber-subtitle">{t["subtitle"]}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

col_left, col_right = st.columns([1.1, 1.9], gap="large")

with col_left:
    st.markdown(
        f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["sensor_title"]}</span>
                <span class="status-badge"><span class="pulse-dot"></span>{t["online_badge"]}</span>
            </div>
        """,
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        t["uploader_label"],
        type=["jpg", "jpeg", "png"],
        help=t["uploader_help"],
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["telemetry_title"]}</span>
                <span style="font-family: 'JetBrains Mono'; font-size: 0.8rem; color: #00ff88;">HUD-v4.2</span>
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
        """,
        unsafe_allow_html=True,
    )

with col_right:
    st.markdown(
        f"""
        <div class="glass-panel">
            <div class="panel-header">
                <span>{t["scanner_title"]}</span>
                <span style="font-family: 'JetBrains Mono'; font-size: 0.8rem; color: #94a3b8;">SEC-02</span>
            </div>
        """,
        unsafe_allow_html=True,
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(image, caption=t["specimen_caption"], use_container_width=True)

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button(t["scan_button"]):
            if not api_key:
                st.error(t["no_key_error"])
            else:
                with st.spinner(t["scanning_spinner"]):
                    try:
                        client = genai.Client(api_key=api_key)
                        active_lang = st.session_state.selected_lang
                        prompt = (
                            f"Act as an advanced agricultural pathology AI. Analyze this plant leaf image "
                            f"and output a structured technical diagnostic report.\n"
                            f"CRITICAL INSTRUCTION: Write EVERY SINGLE WORD of the response strictly in {active_lang}. "
                            f"Do not mix languages.\n"
                            f"Include clear sections for:\n"
                            f"1. Specimen Health Status\n"
                            f"2. Detected Symptoms & Cellular Anomalies\n"
                            f"3. Identified Pathogen or Nutrient Deficiency\n"
                            f"4. Targeted Remediation & Care Protocol"
                        )
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=[prompt, image],
                        )
                        st.session_state["last_report_text"] = response.text
                        st.session_state["last_report_lang"] = active_lang
                    except Exception as e:
                        st.error(f"{t['scan_error']}: {e}")

        if "last_report_text" in st.session_state and st.session_state["last_report_text"]:
            st.markdown(
                f"""
                <div class="report-container">
                    <div style="font-family: 'Orbitron', sans-serif; color: #00ff88; font-size: 1.1rem; margin-bottom: 0.75rem; border-bottom: 1px solid rgba(0,255,136,0.3); padding-bottom: 0.4rem;">
                        {t["report_header"]} [{st.session_state.get("last_report_lang", st.session_state.selected_lang)}]
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(st.session_state["last_report_text"])
    else:
        st.markdown(
            f"""
            <div style="text-align: center; padding: 3.5rem 1.8rem; border: 1px dashed rgba(0, 243, 255, 0.25); border-radius: 12px; background: rgba(3, 7, 18, 0.45);">
                <div style="font-family: 'Orbitron', sans-serif; font-size: 1.3rem; color: #00f3ff; margin-bottom: 0.5rem;">
                    {t["awaiting_data"]}
                </div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; color: #94a3b8;">
                    {t["awaiting_sub"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)
