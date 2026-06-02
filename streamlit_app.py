import streamlit as st
import joblib
import numpy as np
import pandas as pd

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CTG Fetal Health Classifier",
    page_icon="🫀",
    layout="wide"
)

# ── Load Model & Scaler ───────────────────────────────────────────────────────
@st.cache_resource
def load_artifacts():
    model  = joblib.load('rf_best_model.pkl')
    scaler = joblib.load('scaler.pkl')
    return model, scaler

model, scaler = load_artifacts()

# ── Feature Columns (must match training order exactly) ───────────────────────
feature_cols = ['LB', 'AC', 'FM', 'UC', 'ASTV', 'MSTV', 'ALTV', 'MLTV',
                'DL', 'DS', 'DP', 'Width', 'Min', 'Max', 'Nmax', 'Nzeros',
                'Mode', 'Mean', 'Median', 'Variance', 'Tendency']

# ── Title ─────────────────────────────────────────────────────────────────────
st.title("🫀 Fetal Health Classifier")
st.markdown("Predict fetal state from Cardiotocography (CTG) signal features.")
st.markdown("---")

# ── Input Form ────────────────────────────────────────────────────────────────
st.subheader("Enter CTG Feature Values")

col1, col2, col3 = st.columns(3)

with col1:
    LB       = st.slider("LB — FHR Baseline (bpm)",        50,  200, 120)
    AC       = st.number_input("AC — Accelerations/sec",   0.0, 1.0, 0.003, format="%.4f")
    FM       = st.number_input("FM — Fetal Movements/sec", 0.0, 1.0, 0.000, format="%.4f")
    UC       = st.number_input("UC — Uterine Contractions/sec", 0.0, 1.0, 0.007, format="%.4f")
    ASTV     = st.slider("ASTV — % Abnormal Short-Term Variability", 0, 100, 20)
    MSTV     = st.number_input("MSTV — Mean Short-Term Variability", 0.0, 10.0, 1.5, format="%.2f")
    ALTV     = st.slider("ALTV — % Abnormal Long-Term Variability",  0, 100, 5)

with col2:
    MLTV     = st.number_input("MLTV — Mean Long-Term Variability",  0.0, 50.0, 8.0,  format="%.2f")
    DL       = st.number_input("DL — Light Decelerations/sec",       0.0, 1.0,  0.000, format="%.4f")
    DS       = st.number_input("DS — Severe Decelerations/sec",      0.0, 1.0,  0.000, format="%.4f")
    DP       = st.number_input("DP — Prolongued Decelerations/sec",  0.0, 1.0,  0.000, format="%.4f")
    Width    = st.slider("Width — FHR Histogram Width",              0,   300,  70)
    Min      = st.slider("Min — FHR Histogram Min",                  50,  200,  62)
    Max      = st.slider("Max — FHR Histogram Max",                  100, 300,  126)

with col3:
    Nmax     = st.slider("Nmax — Number of Histogram Peaks",   0,  30,  4)
    Nzeros   = st.slider("Nzeros — Number of Histogram Zeros", 0,  10,  0)
    Mode     = st.slider("Mode — FHR Histogram Mode",          50, 200, 120)
    Mean     = st.slider("Mean — FHR Histogram Mean",          50, 200, 137)
    Median   = st.slider("Median — FHR Histogram Median",      50, 200, 121)
    Variance = st.slider("Variance — FHR Histogram Variance",  0,  200, 73)
    Tendency = st.selectbox("Tendency — Histogram Tendency",
                            options=[-1, 0, 1],
                            format_func=lambda x: {-1:"Left(-1)", 0:"Symmetric(0)", 1:"Right(1)"}[x])

# ── Predict ───────────────────────────────────────────────────────────────────
st.markdown("---")

if st.button("🔍 Predict Fetal State", use_container_width=True):
    input_values = [LB, AC, FM, UC, ASTV, MSTV, ALTV, MLTV,
                    DL, DS, DP, Width, Min, Max, Nmax, Nzeros,
                    Mode, Mean, Median, Variance, Tendency]

    input_df     = pd.DataFrame([input_values], columns=feature_cols)
    input_scaled = scaler.transform(input_df)

    prediction   = model.predict(input_scaled)[0]
    probabilities = model.predict_proba(input_scaled)[0]

    label_map = {1: "Normal", 2: "Suspect", 3: "Pathologic"}
    label     = label_map[prediction]

    # ── Display Result ────────────────────────────────────────────────────────
    st.subheader("Prediction Result")

    if prediction == 1:
        st.success(f"✅ Fetal State: **{label}**")
    elif prediction == 2:
        st.warning(f"⚠️ Fetal State: **{label}**")
    else:
        st.error(f"🚨 Fetal State: **{label}**")

    # ── Probability Breakdown ─────────────────────────────────────────────────
    st.subheader("Class Probabilities")
    prob_df = pd.DataFrame({
        'State':       ['Normal (1)', 'Suspect (2)', 'Pathologic (3)'],
        'Probability': probabilities
    })

    c1, c2, c3 = st.columns(3)
    c1.metric("Normal",      f"{probabilities[0]:.1%}")
    c2.metric("Suspect",     f"{probabilities[1]:.1%}")
    c3.metric("Pathologic",  f"{probabilities[2]:.1%}")

    st.progress(float(probabilities[prediction - 1]),
                text=f"Model confidence: {probabilities[prediction-1]:.1%}")

    st.markdown("---")
    st.caption("⚠️ This tool is for educational purposes only and is not a substitute for clinical judgment.")
