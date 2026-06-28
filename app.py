import streamlit as st
import pandas as pd
import joblib

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="CardioVision",
    page_icon="🩺",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

* {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: linear-gradient(160deg, #EBF4FF 0%, #E0EDFB 35%, #F0F4FA 70%, #E8F0FE 100%);
}

.block-container {
    max-width: 97%;
    padding-top: 1rem;
    padding-bottom: 1rem;
}

/* REMOVE EXTRA TOP SPACE */
header[data-testid="stHeader"] {
    background: transparent;
}

/* ========== MAIN TITLE ========== */

.main-title {
    font-size: 50px;
    font-weight: 900;
    color: #0F2B45;
    margin-bottom: 2px;
    letter-spacing: -0.5px;
    text-shadow: 0 1px 2px rgba(15,43,69,0.06);
}

.sub-title {
    font-size: 17px;
    color: #5A7086;
    margin-bottom: 28px;
    font-weight: 500;
    letter-spacing: 0.2px;
}

/* ========== GLASS PANELS ========== */

.panel {
    background: rgba(255, 255, 255, 0.72);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1.5px solid rgba(160, 200, 245, 0.45);
    border-radius: 24px;
    padding: 30px;
    box-shadow:
        0 4px 12px rgba(100, 160, 230, 0.08),
        0 12px 32px rgba(80, 140, 220, 0.10),
        0 24px 60px rgba(60, 120, 200, 0.06),
        inset 0 1px 0 rgba(255, 255, 255, 0.65);
    transition: box-shadow 0.35s ease, border-color 0.35s ease;
}

.panel:hover {
    border-color: rgba(120, 175, 240, 0.60);
    box-shadow:
        0 4px 12px rgba(100, 160, 230, 0.10),
        0 14px 36px rgba(80, 140, 220, 0.14),
        0 28px 70px rgba(60, 120, 200, 0.08),
        inset 0 1px 0 rgba(255, 255, 255, 0.75);
}

/* ========== SECTION HEADINGS ========== */

.section-title {
    color: #0F2B45;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 20px;
    letter-spacing: -0.3px;
}

/* ========== INPUTS ========== */

div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border: 1.5px solid rgba(160, 200, 240, 0.50) !important;
    background: rgba(255, 255, 255, 0.85) !important;
    box-shadow: 0 2px 8px rgba(100, 160, 230, 0.06) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}

div[data-baseweb="select"] > div:hover {
    border-color: rgba(100, 165, 240, 0.70) !important;
    box-shadow: 0 3px 12px rgba(80, 150, 230, 0.12) !important;
}

input {
    border-radius: 12px !important;
    border: 1.5px solid rgba(160, 200, 240, 0.50) !important;
    background: rgba(255, 255, 255, 0.85) !important;
    box-shadow: 0 2px 8px rgba(100, 160, 230, 0.06) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}

input:focus {
    border-color: rgba(80, 150, 235, 0.75) !important;
    box-shadow: 0 0 0 3px rgba(80, 150, 235, 0.15), 0 3px 12px rgba(80, 150, 230, 0.10) !important;
}

/* ========== BUTTON ========== */

div.stButton > button:first-child {
    background: linear-gradient(135deg, #1A3F62 0%, #2A6CAD 100%);
    color: white;
    font-size: 19px;
    font-weight: 700;
    padding: 14px;
    border-radius: 16px;
    border: 1.5px solid rgba(100, 170, 240, 0.25);
    width: 100%;
    margin-top: 18px;
    letter-spacing: 0.3px;
    box-shadow:
        0 4px 14px rgba(30, 80, 140, 0.20),
        0 8px 28px rgba(30, 80, 140, 0.10),
        inset 0 1px 0 rgba(255, 255, 255, 0.15);
    transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
}

div.stButton > button:first-child:hover {
    background: linear-gradient(135deg, #14345A 0%, #2260A0 100%);
    transform: translateY(-2px);
    box-shadow:
        0 6px 18px rgba(30, 80, 140, 0.28),
        0 12px 36px rgba(30, 80, 140, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.20);
}

div.stButton > button:first-child:active {
    transform: translateY(0px);
}

/* ========== METRIC CARDS ========== */

.metric-card {
    padding: 16px 18px;
    border-radius: 16px;
    color: white;
    text-align: center;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-2px);
}

.metric-value {
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -0.3px;
    text-shadow: 0 2px 4px rgba(0,0,0,0.12);
}

.metric-label {
    font-size: 12px;
    font-weight: 500;
    margin-top: 8px;
    opacity: 0.92;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.blue {
    background: linear-gradient(135deg, #1A3F62 0%, #3478B2 100%);
    border: 1.5px solid rgba(120, 185, 255, 0.25);
    box-shadow:
        0 6px 20px rgba(26, 63, 98, 0.25),
        0 14px 40px rgba(52, 120, 178, 0.12),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

.blue:hover {
    box-shadow:
        0 8px 26px rgba(26, 63, 98, 0.32),
        0 18px 48px rgba(52, 120, 178, 0.16),
        inset 0 1px 0 rgba(255, 255, 255, 0.15);
}

.teal {
    background: linear-gradient(135deg, #0F6B66 0%, #22A89E 100%);
    border: 1.5px solid rgba(80, 220, 210, 0.20);
    box-shadow:
        0 6px 20px rgba(15, 107, 102, 0.22),
        0 14px 40px rgba(34, 168, 158, 0.10),
        inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

.teal:hover {
    box-shadow:
        0 8px 26px rgba(15, 107, 102, 0.30),
        0 18px 48px rgba(34, 168, 158, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.14);
}

.purple {
    background: linear-gradient(135deg, #4A3FC4 0%, #7468F0 100%);
    border: 1.5px solid rgba(150, 140, 255, 0.22);
    box-shadow:
        0 6px 20px rgba(74, 63, 196, 0.22),
        0 14px 40px rgba(116, 104, 240, 0.10),
        inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

.purple:hover {
    box-shadow:
        0 8px 26px rgba(74, 63, 196, 0.30),
        0 18px 48px rgba(116, 104, 240, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.14);
}

/* ========== RISK CARDS ========== */

.low-risk {
    background: rgba(220, 252, 231, 0.80);
    backdrop-filter: blur(8px);
    color: #046C4E;
    padding: 20px;
    border-radius: 16px;
    font-size: 20px;
    font-weight: 700;
    border: 1.5px solid rgba(4, 108, 78, 0.18);
    box-shadow:
        0 4px 14px rgba(4, 108, 78, 0.10),
        0 10px 30px rgba(4, 108, 78, 0.05),
        inset 0 1px 0 rgba(255, 255, 255, 0.60);
    text-align: center;
}

.medium-risk {
    background: rgba(255, 243, 214, 0.80);
    backdrop-filter: blur(8px);
    color: #9A6700;
    padding: 20px;
    border-radius: 16px;
    font-size: 20px;
    font-weight: 700;
    border: 1.5px solid rgba(154, 103, 0, 0.15);
    box-shadow:
        0 4px 14px rgba(154, 103, 0, 0.10),
        0 10px 30px rgba(154, 103, 0, 0.05),
        inset 0 1px 0 rgba(255, 255, 255, 0.60);
    text-align: center;
}

.high-risk {
    background: rgba(255, 226, 226, 0.80);
    backdrop-filter: blur(8px);
    color: #B42318;
    padding: 20px;
    border-radius: 16px;
    font-size: 20px;
    font-weight: 700;
    border: 1.5px solid rgba(180, 35, 24, 0.15);
    box-shadow:
        0 4px 14px rgba(180, 35, 24, 0.10),
        0 10px 30px rgba(180, 35, 24, 0.05),
        inset 0 1px 0 rgba(255, 255, 255, 0.60);
    text-align: center;
}

/* ========== INTERPRETATION ========== */

.interpretation {
    background: rgba(220, 235, 255, 0.55);
    backdrop-filter: blur(10px);
    border-left: 5px solid #3478B2;
    border: 1.5px solid rgba(100, 170, 240, 0.30);
    border-left: 5px solid #3478B2;
    padding: 20px;
    border-radius: 14px;
    color: #0F2B45;
    font-size: 16px;
    font-weight: 500;
    line-height: 1.6;
    box-shadow:
        0 3px 12px rgba(80, 150, 230, 0.08),
        0 8px 24px rgba(80, 150, 230, 0.05),
        inset 0 1px 0 rgba(255, 255, 255, 0.50);
}

/* ========== PROGRESS BAR ========== */

div[data-testid="stProgress"] > div > div > div {
    background: linear-gradient(90deg, #3478B2, #5AA0E0) !important;
    border-radius: 10px !important;
}

/* ========== FOOTER ========== */

.footer-note {
    color: #7A8A9B;
    font-size: 13px;
    font-weight: 500;
    margin-top: 12px;
    letter-spacing: 0.2px;
}

/* ========== INFO BOX ========== */

div[data-testid="stAlert"] {
    border-radius: 14px !important;
    border: 1.5px solid rgba(160, 200, 240, 0.40) !important;
    background: rgba(230, 242, 255, 0.60) !important;
    backdrop-filter: blur(8px) !important;
    box-shadow: 0 3px 12px rgba(100, 160, 230, 0.08) !important;
}

/* ========== MEDICAL INFO BUTTON ========== */

.info-btn-wrap div.stButton > button:first-child {
    background: transparent;
    color: #0F2B45;
    font-size: 15px;
    font-weight: 700;
    padding: 8px 20px;
    border-radius: 12px;
    border: 2px solid #0F2B45;
    width: auto;
    margin-top: 12px;
    box-shadow: none;
    letter-spacing: 0.3px;
    transition: all 0.25s ease;
}

.info-btn-wrap div.stButton > button:first-child:hover {
    background: #0F2B45;
    color: white;
    transform: none;
    box-shadow: 0 4px 14px rgba(15, 43, 69, 0.25);
}

/* ========== DIALOG STYLING ========== */

div[data-testid="stDialog"] > div {
    border-radius: 20px !important;
    border: 1.5px solid rgba(140, 190, 245, 0.45) !important;
    box-shadow:
        0 12px 40px rgba(80, 140, 220, 0.18),
        0 30px 80px rgba(60, 120, 200, 0.10) !important;
}

.info-field-name {
    font-size: 15px;
    font-weight: 700;
    color: #0F2B45;
    margin-bottom: 2px;
}

.info-field-desc {
    font-size: 14px;
    font-weight: 400;
    color: #4A6178;
    margin-bottom: 16px;
    line-height: 1.5;
    padding-bottom: 14px;
    border-bottom: 1px solid rgba(140, 190, 245, 0.25);
}

/* ========== COLUMN PANELS ========== */

div[data-testid="stColumn"] > div[data-testid="stVerticalBlockBorderWrapper"] > div {
    background: rgba(255, 255, 255, 0.68);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1.5px solid rgba(140, 190, 245, 0.40);
    border-radius: 24px;
    padding: 28px 24px;
    box-shadow:
        0 4px 12px rgba(100, 160, 230, 0.08),
        0 12px 32px rgba(80, 140, 220, 0.10),
        0 24px 60px rgba(60, 120, 200, 0.06),
        inset 0 1px 0 rgba(255, 255, 255, 0.65);
    transition: box-shadow 0.35s ease, border-color 0.35s ease;
}

div[data-testid="stColumn"] > div[data-testid="stVerticalBlockBorderWrapper"] > div:hover {
    border-color: rgba(110, 170, 240, 0.58);
    box-shadow:
        0 4px 12px rgba(100, 160, 230, 0.10),
        0 14px 36px rgba(80, 140, 220, 0.14),
        0 28px 70px rgba(60, 120, 200, 0.08),
        inset 0 1px 0 rgba(255, 255, 255, 0.75);
}

/* Dark separator on left column */
div[data-testid="stColumn"]:first-child > div[data-testid="stVerticalBlockBorderWrapper"] > div {
    border-right: 3px solid #0F2B45;
    border-top-right-radius: 0;
    border-bottom-right-radius: 0;
}

/* Matching left edge on right column */
div[data-testid="stColumn"]:last-child > div[data-testid="stVerticalBlockBorderWrapper"] > div {
    border-top-left-radius: 0;
    border-bottom-left-radius: 0;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD MODELS
# =========================================================

try:
    best_pipeline = joblib.load("best_pipeline.pkl")
    cluster_pipeline = joblib.load("cluster_pipeline.pkl")
    cluster_risk_map = joblib.load("cluster_risk_map.pkl")

except:
    st.error("Model files not found.")
    st.stop()

# =========================================================
# HELPERS
# =========================================================

LOW_THR = 0.33
HIGH_THR = 0.66

def risk_label(prob):

    if prob < LOW_THR:
        return "Low Risk"

    elif prob < HIGH_THR:
        return "Moderate Risk"

    return "High Risk"

def recommendation(risk):

    if risk == "Low Risk":
        return "The AI model predicts a low likelihood of heart disease. Continue maintaining a healthy lifestyle through regular exercise, a balanced diet, periodic health check-ups, and avoiding smoking. This prediction is intended for decision support and is not a substitute for professional medical diagnosis."

    elif risk == "Moderate Risk":
        return "Regular health monitoring and medical consultation are recommended."

    return "Immediate cardiology consultation and further evaluation are advised."

# =========================================================
# MAPPINGS
# =========================================================

chest_pain_map = {
    "Typical Angina": 1,
    "Atypical Angina": 2,
    "Non-anginal Pain": 3,
    "Asymptomatic": 4
}

ekg_map = {
    "Normal": 0,
    "ST-T Abnormality": 1,
    "Left Ventricular Hypertrophy": 2
}

exercise_map = {
    "No": 0,
    "Yes": 1
}

slope_map = {
    "Upsloping": 1,
    "Flat": 2,
    "Downsloping": 3
}

thallium_map = {
    "Normal": 3,
    "Fixed Defect": 6,
    "Reversible Defect": 7
}

# =========================================================
# MEDICAL INFO DATA
# =========================================================

medical_info = {
    "Age": "Patient age in years. Heart disease risk generally increases with age.",
    "Sex": "Biological sex of the patient. In the dataset: 0 = Female, 1 = Male.",
    "Chest Pain Type": "Type of chest discomfort. It helps identify whether the pain is typical angina, atypical, non-anginal, or asymptomatic.",
    "Blood Pressure": "Resting blood pressure of the patient. Higher values may indicate greater heart strain.",
    "Cholesterol": "Serum cholesterol level in the blood. High cholesterol is a major heart disease risk factor.",
    "Fasting Blood Sugar > 120": "Shows whether fasting blood sugar is above 120 mg/dl. 0 = No, 1 = Yes.",
    "EKG Results": "Resting electrocardiogram result. It helps detect heart rhythm or heart muscle issues.",
    "Maximum Heart Rate": "Highest heart rate achieved during exercise. Lower values may indicate reduced heart efficiency.",
    "Exercise Induced Angina": "Chest pain caused by physical activity. 0 = No, 1 = Yes.",
    "ST Depression": "A change seen in the ECG during exercise. It can be linked to reduced blood flow to the heart.",
    "Slope of ST Segment": "Shape of the ECG ST segment during exercise. It helps indicate heart response to stress.",
    "Number of Major Vessels": "Number of major blood vessels seen in fluoroscopy. More affected vessels may mean higher risk.",
    "Thallium Stress Test": "A nuclear test result showing heart blood flow. It helps detect damaged or poorly supplied heart areas."
}

@st.dialog("Medical Field Information", width="large")
def show_medical_info():
    for field, desc in medical_info.items():
        st.markdown(f'<div class="info-field-name">{field}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="info-field-desc">{desc}</div>', unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

title_col, btn_col = st.columns([4, 1])

with title_col:
    st.markdown(
        '<div class="main-title">CardioVision</div>',
        unsafe_allow_html=True
    )

with btn_col:
    st.markdown('<div class="info-btn-wrap">', unsafe_allow_html=True)
    if st.button("ℹ️ Medical Info."):
        show_medical_info()
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="sub-title">Advanced Heart Disease Risk Assessment and Patient Segmentation System</div>',
    unsafe_allow_html=True
)

# =========================================================
# SIDE BY SIDE LAYOUT
# =========================================================

left, right = st.columns([1.2, 1])

# =========================================================
# LEFT SIDE INPUTS
# =========================================================

with left:



    st.markdown(
        '<div class="section-title">Patient Medical Information</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:

        Age = st.number_input("Age", 1, 120, 50)

        Sex = st.selectbox(
            "Sex",
            ["Female", "Male"]
        )

        BP = st.number_input(
            "Blood Pressure",
            50,
            250,
            120
        )

        Cholesterol = st.number_input(
            "Cholesterol",
            50,
            700,
            200
        )

        chest_pain = st.selectbox(
            "Chest Pain Type",
            list(chest_pain_map.keys())
        )

        exercise_angina = st.selectbox(
            "Exercise Induced Angina",
            list(exercise_map.keys())
        )

    with c2:

        max_hr = st.number_input(
            "Maximum Heart Rate",
            60,
            220,
            150
        )

        st_depression = st.number_input(
            "ST Depression",
            0.0,
            10.0,
            1.0
        )

        fbs_over_120 = st.selectbox(
            "Fasting Blood Sugar > 120",
            ["No", "Yes"]
        )

        ekg_results = st.selectbox(
            "EKG Results",
            list(ekg_map.keys())
        )

        slope_of_st = st.selectbox(
            "Slope of ST Segment",
            list(slope_map.keys())
        )

        num_vessels_fluro = st.selectbox(
            "Number of Major Vessels",
            [0,1,2,3]
        )

        Thallium = st.selectbox(
            "Thallium Stress Test",
            list(thallium_map.keys())
        )

    predict_btn = st.button("Analyze Heart Disease Risk")



# =========================================================
# RIGHT SIDE RESULTS
# =========================================================

with right:



    st.markdown(
        '<div class="section-title">AI Prediction Results</div>',
        unsafe_allow_html=True
    )

    if predict_btn:

        try:

            sex_value = 1 if Sex == "Male" else 0
            fbs_value = 1 if fbs_over_120 == "Yes" else 0

            input_df = pd.DataFrame([{
                "Age": Age,
                "Sex": sex_value,
                "chest_pain_type": chest_pain_map[chest_pain],
                "BP": BP,
                "Cholesterol": Cholesterol,
                "fbs_over_120": fbs_value,
                "ekg_results": ekg_map[ekg_results],
                "max_hr": max_hr,
                "exercise_angina": exercise_map[exercise_angina],
                "st_depression": st_depression,
                "slope_of_st": slope_map[slope_of_st],
                "num_vessels_fluro": num_vessels_fluro,
                "Thallium": thallium_map[Thallium]
            }])

            prob = best_pipeline.predict_proba(input_df)[0][1]

            pred = int(prob >= 0.5)

            risk = risk_label(prob)

            cluster_id = int(cluster_pipeline.predict(input_df)[0])

            cluster_text = cluster_risk_map.get(cluster_id, "Unknown")

            # ============================
            # METRICS
            # ============================

            st.markdown(f"""
            <div class="metric-card blue">
                <div class="metric-value">{prob*100:.2f}%</div>
                <div class="metric-label">Disease Probability</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="metric-card teal">
                <div class="metric-value">
                    {'Presence' if pred else 'Absence'}
                </div>
                <div class="metric-label">Prediction</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="metric-card purple">
                <div class="metric-value">{cluster_text}</div>
                <div class="metric-label">Patient Group</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # ============================
            # RISK
            # ============================

            if risk == "Low Risk":

                st.markdown(
                    f'<div class="low-risk">{risk}</div>',
                    unsafe_allow_html=True
                )

            elif risk == "Moderate Risk":

                st.markdown(
                    f'<div class="medium-risk">{risk}</div>',
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f'<div class="high-risk">{risk}</div>',
                    unsafe_allow_html=True
                )

            st.markdown("<br>", unsafe_allow_html=True)

            st.progress(float(prob))

            st.markdown("<br>", unsafe_allow_html=True)

            # ============================
            # INTERPRETATION
            # ============================

            st.subheader("Health Interpretation")

            st.markdown(
                f'<div class="interpretation">{recommendation(risk)}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="footer-note">Prediction generated using trained machine learning classification and clustering models.</div>',
                unsafe_allow_html=True
            )

        except Exception as e:

            st.error(f"Prediction Error: {e}")

    else:

        st.info("Enter patient medical details and click predict to view analysis.")

