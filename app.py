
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
    initial_sidebar_state="collapsed"
)

# -----------------------------------------------------------------------------
# 2. CYBERPUNK / SCI-FI CSS INJECTION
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
# 3. INTERACTIVE MULTI-STEP LOADING SEQUENCE
# -----------------------------------------------------------------------------
if "boot_complete" not in st.session_state:
    st.session_state.boot_complete = False

if not st.session_state.boot_complete:
    boot_placeholder = st.empty()
    boot_steps = [
        ("[0.04s] INITIALIZING QUANTUM BOTANICAL KERNEL...", 15),
        ("[0.38s] MOUNTING GEMINI 3.5 VISION NEURAL WEIGHTS...", 40),
        ("[0.82s] CALIBRATING CHLOROPHYLL SPECTRAL ANALYZER...", 68),
        ("[1.25s] ESTABLISHING SECURE TELEMETRY UPLINK...", 90),
        ("[1.60s] SYSTEM ONLINE. LAUNCHING DIAGNOSTIC HUD...", 100),
    ]
    
    log_history = ""
    for log_msg, progress_val in boot_steps:
        log_history += f"<div class='terminal-line'>&gt; {log_msg}</div>"
        with boot_placeholder.container():
            st.markdown(f"""
                <div class="boot-terminal">
                    <div class="terminal-header">SYSTEM BOOT // BIO-SCAN OS v4.2</div>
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
# 4. MAIN CYBERPUNK HUD INTERFACE
# -----------------------------------------------------------------------------
api_key = st.secrets.get("GEMINI_API_KEY")

# Glowing Header with corrected name
st.markdown("""
    <div class="cyber-header">
        <div class="cyber-title">Plant Health Diagnostics</div>
        <div class="cyber-subtitle">Co-founder and Founder Nabajit Dutta</div>
    </div>
""", unsafe_allow_html=True)

# Two-Column Architecture
col_left, col_right = st.columns([1.1, 1.9], gap="large")

# --- LEFT COLUMN: SENSOR INGESTION & SYSTEM TELEMETRY ---
with col_left:
    st.markdown("""
        <div class="glass-panel">
            <div class="panel-header">
                <span>📡 SENSOR INGESTION</span>
                <span class="status-badge"><span class="pulse-dot"></span>ONLINE</span>
            </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "UPLOAD SPECIMEN OPTICS [JPG / PNG]",
        type=["jpg", "jpeg", "png"],
        help="Provide a high-resolution leaf scan for cellular pathology detection."
    )
    st.markdown("</div>", unsafe_allow_html=True)

    # Telemetry & Core Status Card
    st.markdown("""
        <div class="glass-panel">
            <div class="panel-header">
                <span>⚙️ CORE TELEMETRY</span>
                <span style="font-family: 'JetBrains Mono'; font-size: 0.8rem; color: #00ff88;">v3.5-LITE</span>
            </div>
            <div class="telemetry-box">
                <div class="telemetry-label">Neural Engine Status</div>
                <div class="telemetry-value" style="color: #00ff88;">ACTIVE // READY</div>
            </div>
            <div class="telemetry-box">
                <div class="telemetry-label">Pathogen Recognition Matrix</div>
                <div class="telemetry-value">99.4% PRECISION</div>
            </div>
            <div class="telemetry-box" style="margin-bottom: 0;">
                <div class="telemetry-label">Spectral Scan Mode</div>
                <div class="telemetry-value" style="color: #00f3ff;">MULTI-LAYER RGB</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# --- RIGHT COLUMN: BIO-SCANNER & DIAGNOSTIC OUTPUT ---
with col_right:
    st.markdown("""
        <div class="glass-panel">
            <div class="panel-header">
                <span>🧬 BIO-SCANNER & PATHOLOGY MATRIX</span>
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
        
        if st.button("⚡ INITIATE DEEP CELLULAR SCAN"):
            if not api_key:
                st.error("CRITICAL SYSTEM FAULT: GEMINI_API_KEY NOT DETECTED IN SECRETS.")
            else:
                with st.spinner("EXECUTING NEURAL PATHOLOGY DIAGNOSTICS..."):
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
                                    📋 DIAGNOSTIC TELEMETRY REPORT
                                </div>
                                {response.text}
                            </div>
                        """, unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"SCAN PIPELINE INTERRUPTED: {e}")
    else:
        st.markdown("""
            <div style="text-align: center; padding: 4rem 2rem; border: 1px dashed rgba(0, 243, 255, 0.25); border-radius: 12px; background: rgba(3, 7, 18, 0.4);">
                <div style="font-family: 'Orbitron', sans-serif; font-size: 1.3rem; color: #00f3ff; margin-bottom: 0.5rem;">
                    AWAITING SPECIMEN DATA
                </div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; color: #94a3b8;">
                    &lt; Upload a high-resolution leaf scan in the Sensor Ingestion module to engage neural diagnostics &gt;
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
