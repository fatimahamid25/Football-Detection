
import streamlit as st
from ultralytics import YOLO
from PIL import Image
from io import BytesIO
import pandas as pd
import hashlib

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Football Intelligence | AI Analytics",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# DESIGN
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #101820;
    --panel: #19232D;
    --panel2: #202D38;
    --border: #34434F;
    --lime: #B5F36B;
    --text: #F3F6F8;
    --muted: #A5B2BE;
}

.stApp {
    background:
        radial-gradient(ellipse at 90% 0%, #27374455, transparent 38%),
        #101820;
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 3rem 3rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
    letter-spacing: -0.6px;
}

[data-testid="stSidebar"] {
    background: #151F28;
    border-right: 1px solid #303D48;
}

[data-testid="stSidebar"] .block-container {
    padding: 1.8rem 1.2rem;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #202D38, #19242E);
    border: 1px solid #354652;
    border-radius: 14px;
    padding: 18px 20px;
    transition: 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: var(--lime);
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #AAB7C2 !important;
    font-size: 13px;
}

[data-testid="stMetricValue"] {
    color: var(--lime) !important;
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stFileUploader"] {
    background: #192630;
    border: 1px dashed #586A76;
    border-radius: 14px;
    padding: 13px;
    transition: 0.2s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--lime);
    background: #202F39;
}

.stButton > button {
    background: var(--lime);
    color: #172119;
    border: none;
    border-radius: 9px;
    min-height: 45px;
    font-weight: 800;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #D0FF91;
    color: #172119;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px #B5F36B25;
}

.stDownloadButton > button {
    background: #25343F;
    color: var(--lime);
    border: 1px solid #53636D;
    border-radius: 9px;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #344652;
    color: white;
    border-color: var(--lime);
}

.stTabs [data-baseweb="tab-list"] {
    background: #192630;
    border-radius: 10px;
    padding: 6px;
    gap: 5px;
}

.stTabs [data-baseweb="tab"] {
    color: #AAB7C2;
    border-radius: 7px;
    padding: 10px 16px;
}

.stTabs [aria-selected="true"] {
    background: #34433D !important;
    color: var(--lime) !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background: var(--lime);
}

div[data-testid="stImage"] img {
    border-radius: 12px;
    border: 1px solid #34434F;
}

[data-testid="stDataFrame"] {
    border: 1px solid #34434F;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #34434F;
}

.small-label {
    color: var(--lime);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 7px;
}

.hero {
    background: linear-gradient(115deg, #202E39, #17232D 75%);
    border: 1px solid #3A4B57;
    border-radius: 17px;
    padding: 29px 32px;
    margin-bottom: 26px;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "⚽";
    position: absolute;
    right: 38px;
    top: 22px;
    font-size: 85px;
    opacity: 0.08;
    transform: rotate(-18deg);
}

.hero-kicker {
    color: var(--lime);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    color: #F4F7FA;
    font-size: clamp(27px, 3.5vw, 39px);
    font-weight: 700;
    line-height: 1.2;
    margin-top: 12px;
}

.hero-subtitle {
    color: #AAB8C3;
    font-size: 14px;
    line-height: 1.7;
    max-width: 650px;
    margin-top: 10px;
}

.panel {
    background: #192630;
    border: 1px solid #354652;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 12px;
}

.panel-label {
    color: #A5B2BE;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.panel-value {
    color: #F4F7FA;
    font-size: 16px;
    font-weight: 700;
    margin-top: 6px;
    overflow-wrap: anywhere;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #F3F6F8;
    margin-bottom: 13px;
}

.section-note {
    color: #A5B2BE;
    font-size: 13px;
    margin-bottom: 15px;
}

.footer {
    border-top: 1px solid #34434F;
    text-align: center;
    padding: 22px 10px 5px;
    margin-top: 35px;
    color: #84929E;
    font-size: 12px;
    line-height: 2;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }
    .hero {
        padding: 22px;
    }
    .hero:after {
        right: 15px;
        font-size: 55px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# MODEL
# ==================================================

@st.cache_resource
def load_model():
    return YOLO("best.pt")


# ==================================================
# SESSION STATE
# ==================================================

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#B5F36B!important;'>⚽ MATCH IQ</h2>",
        unsafe_allow_html=True
    )

    st.caption("FOOTBALL COMPUTER VISION")

    st.divider()

    st.markdown("### Detection Settings")

    confidence = st.slider(
        "Confidence threshold",
        min_value=0.05,
        max_value=0.90,
        value=0.15,
        step=0.05
    )

    st.caption(
        f"Minimum confidence: {confidence:.0%}"
    )

    st.divider()

    st.markdown("### Model Information")

    st.markdown("""
    **Model:** YOLOv8n

    **Framework:** Ultralytics

    **Task:** Object Detection

    **Classes:**
    - ⚽ Ball
    - 👤 Player
    """)

    st.divider()

    st.markdown("### Test Set Performance")

    c1, c2 = st.columns(2)
    c1.metric("Precision", "89.6%")
    c2.metric("Recall", "62.1%")

    c1, c2 = st.columns(2)
    c1.metric("mAP50", "64.1%")
    c2.metric("mAP50-95", "40.8%")

    st.caption("Results from the held-out test dataset.")

    st.divider()

    st.caption(
        "Built using Deep Learning, Computer Vision "
        "and YOLOv8."
    )


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">● AI-POWERED MATCH INTELLIGENCE</div>
    <div class="hero-title">Football Intelligence</div>
    <div style="color:#B5F36B;font-weight:700;font-size:17px;">
        Player & Ball Detection
    </div>
    <div class="hero-subtitle">
        Analyze football images with computer vision.
        Detect players and the ball, explore prediction confidence,
        and view detailed detection results.
    </div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# UPLOAD SECTION
# ==================================================

st.markdown(
    '<div class="small-label">01 / ANALYSIS WORKSPACE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Upload Match Image</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose a football image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    file_bytes = uploaded_file.getvalue()
    current_hash = hashlib.md5(file_bytes).hexdigest()

    if st.session_state.file_hash != current_hash:
        st.session_state.analysis = None
        st.session_state.file_hash = current_hash

    image = Image.open(BytesIO(file_bytes)).convert("RGB")

    left, right = st.columns([1.25, 1])

    with left:
        st.markdown("#### Uploaded Image")
        st.image(image, use_container_width=True)

    with right:
        st.markdown("#### Image Details")

        st.markdown(f"""
        <div class="panel">
            <div class="panel-label">FILE NAME</div>
            <div class="panel-value">{uploaded_file.name}</div>
        </div>
        <div class="panel">
            <div class="panel-label">IMAGE RESOLUTION</div>
            <div class="panel-value">{image.width} × {image.height}</div>
        </div>
        <div class="panel">
            <div class="panel-label">CONFIDENCE THRESHOLD</div>
            <div class="panel-value">{confidence:.0%}</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("⚡ RUN DETECTION", use_container_width=True):

        try:
            with st.spinner("Analyzing image with YOLOv8..."):

                model = load_model()

                results = model.predict(
                    source=image,
                    conf=confidence,
                    imgsz=640,
                    verbose=False
                )

                result = results[0]

                annotated = result.plot()[:, :, ::-1]
                annotated_image = Image.fromarray(annotated)

                records = []

                for box in result.boxes:

                    class_id = int(box.cls[0])
                    label = result.names[class_id]
                    score = float(box.conf[0])

                    x1, y1, x2, y2 = box.xyxy[0].tolist()

                    records.append({
                        "Object": label.title(),
                        "Confidence (%)": round(score * 100, 2),
                        "X1": round(x1, 1),
                        "Y1": round(y1, 1),
                        "X2": round(x2, 1),
                        "Y2": round(y2, 1)
                    })

                detections = pd.DataFrame(
                    records,
                    columns=[
                        "Object", "Confidence (%)",
                        "X1", "Y1", "X2", "Y2"
                    ]
                )

                players = sum(
                    row["Object"].lower() == "player"
                    for row in records
                )

                balls = sum(
                    row["Object"].lower() == "ball"
                    for row in records
                )

                st.session_state.analysis = {
                    "original": image.copy(),
                    "annotated": annotated_image,
                    "records": detections,
                    "players": players,
                    "balls": balls,
                    "total": len(records),
                    "threshold": confidence
                }

            st.success("Analysis completed successfully!")

        except Exception as error:
            st.error(f"Detection error: {error}")


# ==================================================
# RESULTS DASHBOARD
# ==================================================

if st.session_state.analysis is not None:

    data = st.session_state.analysis
    detections = data["records"]

    st.divider()

    st.markdown(
        '<div class="small-label">02 / MATCH OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Detection Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("👤 Players Detected", data["players"])
    c2.metric("⚽ Balls Detected", data["balls"])
    c3.metric("◎ Total Detections", data["total"])

    st.caption(
        f"Results generated at a confidence threshold of "
        f"{data['threshold']:.0%}."
    )

    st.divider()

    st.markdown(
        '<div class="small-label">03 / VISUAL & DATA ANALYSIS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Analysis Results</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3 = st.tabs([
        "Visual Results",
        "Analytics",
        "Detection Records"
    ])

    # VISUAL RESULTS

    with tab1:

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Original Image")
            st.image(
                data["original"],
                use_container_width=True
            )

        with col2:
            st.markdown("#### Detected Objects")
            st.image(
                data["annotated"],
                use_container_width=True
            )

        buffer = BytesIO()
        data["annotated"].save(buffer, format="PNG")

        st.download_button(
            "⬇ Download Detection Image",
            data=buffer.getvalue(),
            file_name="football_detection.png",
            mime="image/png",
            use_container_width=True
        )

    # ANALYTICS

    with tab2:

        if not detections.empty:

            st.markdown("#### Object Distribution")

            distribution = pd.DataFrame({
                "Count": [
                    data["players"],
                    data["balls"]
                ]
            }, index=["Players", "Ball"])

            st.bar_chart(
                distribution,
                color="#B5F36B"
            )

            st.markdown("#### Confidence by Object")

            confidence_data = detections.groupby(
                "Object"
            )["Confidence (%)"].mean()

            st.bar_chart(
                confidence_data,
                color="#91B8E8"
            )

            st.markdown("#### Average Confidence")

            for label in ["Player", "Ball"]:

                subset = detections[
                    detections["Object"] == label
                ]

                if not subset.empty:

                    average = subset["Confidence (%)"].mean()

                    st.write(
                        f"**{label}: {average:.2f}%**"
                    )

                    st.progress(
                        min(int(average), 100)
                    )

        else:
            st.info("No objects detected in this image.")

    # DETECTION RECORDS

    with tab3:

        st.markdown("#### Bounding Box Information")

        if not detections.empty:

            st.dataframe(
                detections,
                use_container_width=True,
                hide_index=True
            )

            csv = detections.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇ Download CSV Report",
                data=csv,
                file_name="football_detection_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:
            st.info("No detection records available.")

    st.caption(
        "Confidence scores represent individual prediction confidence, "
        "not the overall accuracy of the model."
    )


# ==================================================
# EMPTY STATE
# ==================================================

else:

    st.markdown("""
    <div class="panel" style="padding:25px;">
        <div class="small-label">READY FOR ANALYSIS</div>
        <h3 style="margin-top:8px;">Your analysis workspace is ready.</h3>
        <p style="color:#A5B2BE;line-height:1.7;">
            Upload a football image to begin. The system will identify
            players and the ball, display bounding boxes and provide
            prediction statistics.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    <strong style="color:#B5F36B;">FOOTBALL INTELLIGENCE</strong>
    <br>
    DEEP LEARNING · COMPUTER VISION · YOLOv8
    <br>
    Built with Streamlit and Ultralytics
</div>
""", unsafe_allow_html=True)
