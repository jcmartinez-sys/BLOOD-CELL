"""
🩸 BLOOD CELL DESTROYER 3000 💀
Badass blood smear analyzer powered by YOLO + Streamlit
"""

import io
import time
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
import streamlit as st
from PIL import Image

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🩸 BLOOD CELL DESTROYER 3000",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Black+Ops+One&family=Rajdhani:wght@700&family=Orbitron:wght@900&display=swap');

/* ── Root Variables ── */
:root {
    --red: #FF2200;
    --blue: #0033CC;
    --gold: #FFD700;
    --fire1: #FF4500;
    --fire2: #FF8C00;
    --glow: 0 0 20px #FF2200, 0 0 40px #FF4500;
}

/* ── Background ── */
.stApp {
    background: radial-gradient(ellipse at top, #1a0000 0%, #0a0005 50%, #000011 100%);
    min-height: 100vh;
}

/* ── Animated fire border at top ── */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 5px;
    background: linear-gradient(90deg, #FF2200, #FF8C00, #FFD700, #FF8C00, #FF2200);
    background-size: 300% 100%;
    animation: fireLine 2s linear infinite;
    z-index: 9999;
}

@keyframes fireLine {
    0%   { background-position: 0% 50%; }
    100% { background-position: 300% 50%; }
}

/* ── Hero title ── */
.hero-title {
    font-family: 'Black Ops One', cursive;
    font-size: clamp(2rem, 6vw, 4.5rem);
    text-align: center;
    background: linear-gradient(180deg, #FFD700 0%, #FF4500 50%, #FF2200 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-shadow: none;
    filter: drop-shadow(0 0 30px #FF4500);
    animation: pulse-glow 2s ease-in-out infinite alternate;
    line-height: 1.1;
    margin: 0;
}

@keyframes pulse-glow {
    from { filter: drop-shadow(0 0 20px #FF2200); }
    to   { filter: drop-shadow(0 0 50px #FFD700) drop-shadow(0 0 80px #FF4500); }
}

.hero-subtitle {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(0.7rem, 2vw, 1rem);
    text-align: center;
    color: #FFD700;
    letter-spacing: 6px;
    margin-top: 0.5rem;
    animation: flicker 3s linear infinite;
}

@keyframes flicker {
    0%, 95%, 100% { opacity: 1; }
    96%            { opacity: 0.3; }
    97%            { opacity: 1; }
    98%            { opacity: 0.1; }
    99%            { opacity: 1; }
}

/* ── Flag banner ── */
.flag-banner {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 12px;
    font-size: 2rem;
    margin: 0.5rem 0 1rem;
    animation: sway 3s ease-in-out infinite;
}

@keyframes sway {
    0%, 100% { transform: rotate(-1deg); }
    50%       { transform: rotate(1deg); }
}

/* ── Explosion banner ── */
.explosion-row {
    text-align: center;
    font-size: 1.5rem;
    letter-spacing: 4px;
    color: #FF4500;
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    margin-bottom: 1.5rem;
    animation: shake 0.5s ease-in-out infinite;
}

@keyframes shake {
    0%, 100% { transform: translateX(0); }
    25%       { transform: translateX(-2px); }
    75%       { transform: translateX(2px); }
}

/* ── Stat cards ── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: 12px;
    margin: 1.5rem 0;
}

.stat-card {
    background: linear-gradient(135deg, rgba(255,34,0,0.15) 0%, rgba(0,0,20,0.9) 100%);
    border: 1px solid rgba(255, 68, 0, 0.5);
    border-radius: 12px;
    padding: 16px 10px;
    text-align: center;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}

.stat-card:hover {
    transform: scale(1.05) translateY(-4px);
    box-shadow: 0 0 25px rgba(255,68,0,0.6);
}

.stat-card::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: conic-gradient(transparent 0deg, rgba(255,68,0,0.1) 90deg, transparent 180deg);
    animation: spin 4s linear infinite;
}

@keyframes spin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}

.stat-emoji   { font-size: 2rem; display: block; }
.stat-number  { font-family: 'Orbitron', sans-serif; font-size: 2rem; font-weight: 900; color: #FFD700; display: block; }
.stat-label   { font-family: 'Rajdhani', sans-serif; font-size: 0.8rem; color: #FF8C00; letter-spacing: 2px; display: block; margin-top: 4px; }

/* ── Section headers ── */
.section-title {
    font-family: 'Black Ops One', cursive;
    font-size: 1.6rem;
    color: #FF4500;
    text-align: center;
    margin: 1.5rem 0 1rem;
    text-shadow: 0 0 20px #FF2200;
    letter-spacing: 3px;
}

/* ── Mode tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: transparent;
}

.stTabs [data-baseweb="tab"] {
    font-family: 'Black Ops One', cursive !important;
    font-size: 1rem !important;
    color: #FF8C00 !important;
    background: rgba(255,68,0,0.1) !important;
    border: 1px solid #FF4500 !important;
    border-radius: 8px !important;
    padding: 8px 20px !important;
    letter-spacing: 2px;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #FF2200, #FF8C00) !important;
    color: white !important;
    box-shadow: 0 0 20px rgba(255,68,0,0.6) !important;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Black Ops One', cursive !important;
    font-size: 1.1rem !important;
    letter-spacing: 3px !important;
    background: linear-gradient(135deg, #FF2200, #CC0000) !important;
    color: white !important;
    border: 2px solid #FFD700 !important;
    border-radius: 8px !important;
    padding: 14px 30px !important;
    width: 100% !important;
    transition: all 0.2s !important;
    text-shadow: 0 0 10px rgba(255,200,0,0.5) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #FFD700, #FF4500) !important;
    box-shadow: 0 0 30px rgba(255, 68, 0, 0.8) !important;
    transform: scale(1.02) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0000 0%, #000010 100%);
    border-right: 2px solid rgba(255,68,0,0.4);
}

[data-testid="stSidebar"] * { color: #FFD700 !important; }

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    border: 2px dashed #FF4500 !important;
    border-radius: 12px !important;
    background: rgba(255,34,0,0.05) !important;
}

/* ── Image display ── */
[data-testid="stImage"] {
    border: 2px solid rgba(255,68,0,0.5);
    border-radius: 12px;
    overflow: hidden;
}

/* ── Info boxes ── */
.info-box {
    background: linear-gradient(135deg, rgba(0,50,200,0.2), rgba(0,0,30,0.95));
    border: 1px solid rgba(0, 80, 255, 0.5);
    border-radius: 12px;
    padding: 16px;
    margin: 1rem 0;
    font-family: 'Rajdhani', sans-serif;
    color: #aaddff;
    font-size: 1rem;
    line-height: 1.6;
}

.warning-box {
    background: linear-gradient(135deg, rgba(255,100,0,0.2), rgba(20,0,0,0.95));
    border: 1px solid rgba(255,100,0,0.5);
    border-radius: 12px;
    padding: 16px;
    margin: 1rem 0;
    font-family: 'Rajdhani', sans-serif;
    color: #ffcc88;
    font-size: 1rem;
}

/* ── Progress bar ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #FF2200, #FFD700) !important;
}

/* ── Sliders ── */
.stSlider > div > div > div > div {
    background: #FF2200 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0a0a; }
::-webkit-scrollbar-thumb { background: #FF2200; border-radius: 3px; }

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 20px;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.65rem;
    color: rgba(255,68,0,0.5);
    letter-spacing: 3px;
    margin-top: 3rem;
    border-top: 1px solid rgba(255,68,0,0.2);
}
</style>
""", unsafe_allow_html=True)

# ── Constants ─────────────────────────────────────────────────────────────────
MODEL_PATH = Path(__file__).parent / "blood_detector_model.pt"
CONF_DEFAULT = 0.25
IOU_DEFAULT  = 0.70
IMGSZ        = 640

WBC_SUBTYPES = {"Neutrophil", "Lymphocyte", "Monocyte", "Eosinophil", "Basophil"}

CLASS_INFO = {
    "RBC":        {"emoji": "🔴", "color": (255, 60,  60),  "desc": "Red Blood Cell"},
    "Platelets":  {"emoji": "🟢", "color": (60,  220, 60),  "desc": "Thrombocyte"},
    "Neutrophil": {"emoji": "🔵", "color": (60,  100, 255), "desc": "WBC — Neutrophil"},
    "Lymphocyte": {"emoji": "💙", "color": (100, 60,  255), "desc": "WBC — Lymphocyte"},
    "Monocyte":   {"emoji": "🟣", "color": (200, 60,  220), "desc": "WBC — Monocyte"},
    "Eosinophil": {"emoji": "🟠", "color": (255, 140, 60),  "desc": "WBC — Eosinophil"},
    "Basophil":   {"emoji": "⚪", "color": (200, 200, 200), "desc": "WBC — Basophil"},
}


# ── Load model (cached) ───────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_model():
    from ultralytics import YOLO
    return YOLO(str(MODEL_PATH))


# ── Inference ─────────────────────────────────────────────────────────────────
def run_inference(pil_image: Image.Image, conf: float, iou: float):
    model = load_model()
    img_np = np.array(pil_image.convert("RGB"))
    results = model.predict(
        source=img_np,
        conf=conf,
        iou=iou,
        imgsz=IMGSZ,
        save=False,
        verbose=False,
    )
    r = results[0]
    boxes   = r.boxes.xyxy.cpu().numpy()
    classes = r.boxes.cls.cpu().numpy().astype(int)
    confs   = r.boxes.conf.cpu().numpy()
    names   = [r.names[c] for c in classes]
    return img_np, boxes, classes, confs, names, r.names


def annotate_image(img_np, boxes, classes, confs, class_names_map):
    out = img_np.copy()
    font = cv2.FONT_HERSHEY_SIMPLEX
    for (x1, y1, x2, y2), cls, cf in zip(boxes, classes, confs):
        name  = class_names_map[int(cls)]
        color = CLASS_INFO.get(name, {}).get("color", (200, 200, 200))
        # BGR for OpenCV
        bgr   = (color[2], color[1], color[0])
        x1, y1, x2, y2 = map(int, (x1, y1, x2, y2))
        cv2.rectangle(out, (x1, y1), (x2, y2), bgr, 2)
        label = f"{name} {cf:.2f}"
        fs, ft = 0.45, 1
        (tw, th), _ = cv2.getTextSize(label, font, fs, ft)
        ly = y1 - 4 if y1 - th - 6 > 0 else y1 + th + 6
        cv2.rectangle(out, (x1, ly - th - 4), (x1 + tw + 4, ly + 2), bgr, -1)
        cv2.putText(out, label, (x1 + 2, ly - 1), font, fs, (255, 255, 255), ft, cv2.LINE_AA)
    return out


def pil_to_bytes(pil_img: Image.Image) -> bytes:
    buf = io.BytesIO()
    pil_img.save(buf, format="PNG")
    return buf.getvalue()


# ── Render results ─────────────────────────────────────────────────────────────
def render_results(img_np, boxes, classes, confs, names, class_names_map):
    annotated = annotate_image(img_np, boxes, classes, confs, class_names_map)
    st.markdown('<div class="section-title">💥 CLASSIFIED TARGETS 💥</div>', unsafe_allow_html=True)
    st.image(annotated, channels="RGB", use_container_width=True)

    dl_img = Image.fromarray(annotated)
    st.download_button(
        label="💾 DOWNLOAD RESULT",
        data=pil_to_bytes(dl_img),
        file_name="blood_analysis_result.png",
        mime="image/png",
    )

    if len(boxes) == 0:
        st.markdown('<div class="warning-box">⚠️ No cells detected. Try lowering the confidence threshold.</div>', unsafe_allow_html=True)
        return

    counts = Counter(names)
    wbc_total = sum(v for k, v in counts.items() if k in WBC_SUBTYPES)

    st.markdown('<div class="section-title">📊 CELL COUNT INTEL</div>', unsafe_allow_html=True)

    cards_html = '<div class="stat-grid">'
    for cls_name, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        info = CLASS_INFO.get(cls_name, {"emoji": "🔬", "desc": cls_name})
        cards_html += f"""
        <div class="stat-card">
            <span class="stat-emoji">{info['emoji']}</span>
            <span class="stat-number">{cnt}</span>
            <span class="stat-label">{cls_name}</span>
        </div>"""
    cards_html += f"""
        <div class="stat-card">
            <span class="stat-emoji">🧬</span>
            <span class="stat-number">{len(boxes)}</span>
            <span class="stat-label">TOTAL</span>
        </div>"""
    if wbc_total:
        cards_html += f"""
        <div class="stat-card">
            <span class="stat-emoji">⚔️</span>
            <span class="stat-number">{wbc_total}</span>
            <span class="stat-label">TOTAL WBC</span>
        </div>"""
    cards_html += '</div>'
    st.markdown(cards_html, unsafe_allow_html=True)

    if wbc_total:
        st.markdown('<div class="section-title">🩺 WBC DIFFERENTIAL</div>', unsafe_allow_html=True)
        diff_html = ""
        for sub in WBC_SUBTYPES:
            cnt = counts.get(sub, 0)
            pct = cnt / wbc_total * 100 if wbc_total else 0
            info = CLASS_INFO.get(sub, {"emoji": "🔬"})
            diff_html += f"<b>{info['emoji']} {sub}:</b> {cnt} ({pct:.1f}%)<br>"
        st.markdown(f'<div class="info-box">{diff_html}</div>', unsafe_allow_html=True)

    avg_conf = float(np.mean(confs)) if len(confs) else 0
    st.markdown(
        f'<div class="info-box">🎯 <b>Detections:</b> {len(boxes)} &nbsp;|&nbsp; '
        f'📈 <b>Avg Confidence:</b> {avg_conf:.1%}</div>',
        unsafe_allow_html=True,
    )


# ── HERO HEADER ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="padding: 1.5rem 1rem 0.5rem;">
  <h1 class="hero-title">🩸 BLOOD CELL DESTROYER 3000 💀</h1>
  <p class="hero-subtitle">⚡ POWERED BY AI · YOLO DETECTION ENGINE · MADE IN THE USA ⚡</p>
  <div class="flag-banner">🇺🇸 🔥 🚛 💥 🎖️ 🔥 🇺🇸</div>
  <div class="explosion-row">💣 ANALYZE · DETECT · DOMINATE 💣</div>
</div>
""", unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎛️ MISSION CONTROL")
    st.markdown("---")

    if MODEL_PATH.exists():
        size_mb = MODEL_PATH.stat().st_size / 1e6
        st.markdown(f"**🤖 Model:** YOLO26-M\n\n**💾 Size:** {size_mb:.1f} MB\n\n**📐 Input:** 640×640")
        st.markdown("**🏆 Performance:**")
        st.markdown("- Precision: **85.0%**\n- Recall: **84.8%**\n- mAP@50: **87.5%**")
    else:
        st.error("⚠️ Model not found!")

    st.markdown("---")
    st.markdown("### ⚙️ DETECTION SETTINGS")
    conf_thresh = st.slider("🎯 Confidence", 0.05, 0.95, CONF_DEFAULT, 0.05,
                            help="Higher = fewer but more certain detections")
    iou_thresh  = st.slider("🔗 IoU (NMS)", 0.10, 0.95, IOU_DEFAULT, 0.05,
                            help="Higher = allows more overlapping boxes")

    st.markdown("---")
    st.markdown("### 🧬 CELL LEGEND")
    for name, info in CLASS_INFO.items():
        st.markdown(f"{info['emoji']} **{name}** — {info['desc']}")

    st.markdown("---")
    st.markdown('<div class="warning-box">⚠️ <b>Research use only.</b> Not a medical device. Do not use for diagnosis.</div>', unsafe_allow_html=True)

# ── MAIN TABS ─────────────────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["📁 UPLOAD IMAGE", "📸 WEBCAM CAPTURE"])

# ── TAB 1 : Upload ─────────────────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="section-title">🔥 DROP YOUR SMEAR IMAGE HERE 🔥</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "Supported formats: JPG, PNG, JPEG",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded:
        pil_img = Image.open(uploaded)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**📷 Original Image**")
            st.image(pil_img, use_container_width=True)
        with col2:
            st.markdown("**📊 Image Info**")
            w, h = pil_img.size
            st.markdown(f'<div class="info-box">📐 Size: {w}×{h} px<br>📁 Format: {pil_img.format or "PNG"}<br>🎨 Mode: {pil_img.mode}</div>', unsafe_allow_html=True)

        if st.button("💥 DESTROY & ANALYZE 💥", key="btn_upload"):
            if not MODEL_PATH.exists():
                st.error("Model file not found!")
            else:
                with st.spinner("🔬 Nuking your blood cells..."):
                    bar = st.progress(0)
                    for i in range(60):
                        time.sleep(0.01)
                        bar.progress(i + 1)
                    img_np, boxes, classes, confs, names, class_names_map = run_inference(pil_img, conf_thresh, iou_thresh)
                    for i in range(60, 100):
                        time.sleep(0.005)
                        bar.progress(i + 1)
                bar.empty()
                st.balloons()
                render_results(img_np, boxes, classes, confs, names, class_names_map)

# ── TAB 2 : Webcam ─────────────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-title">📸 LIVE WEBCAM CAPTURE 📸</div>', unsafe_allow_html=True)
    st.markdown('<div class="info-box">🎥 Point your camera at the blood smear slide and click <b>Take Photo</b>. The AI will instantly classify all cells in the frame.</div>', unsafe_allow_html=True)

    cam_img = st.camera_input("📷 Take a photo of your blood smear", label_visibility="collapsed")

    if cam_img:
        pil_img = Image.open(cam_img)
        if st.button("💥 ANALYZE WEBCAM SHOT 💥", key="btn_webcam"):
            if not MODEL_PATH.exists():
                st.error("Model file not found!")
            else:
                with st.spinner("🔬 AI is going BEAST MODE on your cells..."):
                    bar = st.progress(0)
                    for i in range(70):
                        time.sleep(0.008)
                        bar.progress(i + 1)
                    img_np, boxes, classes, confs, names, class_names_map = run_inference(pil_img, conf_thresh, iou_thresh)
                    for i in range(70, 100):
                        time.sleep(0.005)
                        bar.progress(i + 1)
                bar.empty()
                st.balloons()
                render_results(img_np, boxes, classes, confs, names, class_names_map)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    🇺🇸 BLOOD CELL DESTROYER 3000 · YOLO26-M · ULTRALYTICS · STREAMLIT 🇺🇸<br>
    💀 FOR RESEARCH USE ONLY — NOT A MEDICAL DEVICE 💀<br>
    🔥 BUILT WITH FIRE AND AMERICAN SPIRIT 🔥
</div>
""", unsafe_allow_html=True)
