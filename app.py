import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json
import time

# ─────────────────────────────────────────────
# PAGE CONFIG  (must be first Streamlit call)
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Cardioguard-AI",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# GLOBAL CSS  – dark/light responsive theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Font ─────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ── Animated gradient header ────── */
.hero-banner {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 40%, #0f3460 70%, #533483 100%);
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(0,0,0,0.4);
}
.hero-banner::before {
    content: '';
    position: absolute; top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(255,100,120,0.08) 0%, transparent 60%);
    animation: pulse-bg 6s ease-in-out infinite alternate;
}
@keyframes pulse-bg {
    0%  { transform: scale(1) translate(0,0); }
    100%{ transform: scale(1.1) translate(5%,5%); }
}
.hero-title {
    font-size: 2.8rem; font-weight: 800;
    background: linear-gradient(90deg, #ff6b9d, #ff9a9e, #ffecd2);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin: 0 0 0.5rem 0;
}
.hero-subtitle {
    color: rgba(255,255,255,0.75); font-size: 1.05rem; font-weight: 400;
    margin: 0;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,107,157,0.2);
    color: #ff6b9d;
    border: 1px solid rgba(255,107,157,0.4);
    border-radius: 50px;
    padding: 4px 14px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

/* ── Metric cards ────────────────── */
.metric-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0.02) 100%);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    text-align: center;
    transition: transform .25s, box-shadow .25s;
    backdrop-filter: blur(10px);
}
.metric-card:hover { transform: translateY(-4px); box-shadow: 0 12px 40px rgba(0,0,0,0.25); }
.metric-value { font-size: 2rem; font-weight: 800; }
.metric-label { font-size: 0.78rem; color: rgba(255,255,255,0.55); font-weight: 500; margin-top: 4px; letter-spacing: .5px; text-transform: uppercase; }

/* ── Section headers ─────────────── */
.section-header {
    display: flex; align-items: center; gap: 10px;
    font-size: 1.1rem; font-weight: 700;
    color: #f0f0f0;
    border-left: 4px solid #ff6b9d;
    padding-left: 12px;
    margin: 1.5rem 0 1rem 0;
}

/* ── Risk gauge wrapper ──────────── */
.gauge-container {
    background: linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.01) 100%);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 1rem;
}

/* ── Risk badge ──────────────────── */
.risk-badge {
    display: inline-block; border-radius: 50px;
    padding: 8px 24px; font-size: 1rem; font-weight: 700;
    letter-spacing: .5px; text-transform: uppercase;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}
.risk-low      { background: linear-gradient(90deg,#00b09b,#96c93d); color:#fff; }
.risk-moderate { background: linear-gradient(90deg,#f7971e,#ffd200); color:#222; }
.risk-high     { background: linear-gradient(90deg,#f7971e,#ff4e50); color:#fff; }
.risk-critical { background: linear-gradient(90deg,#c0392b,#900   ); color:#fff; }

/* ── Recommendation card ─────────── */
.rec-card {
    border-radius: 14px; padding: 1rem 1.4rem;
    margin: .5rem 0; border-left: 5px solid;
    background: rgba(255,255,255,0.04);
}
.rec-positive { border-color: #00b09b; }
.rec-warning  { border-color: #f7971e; }
.rec-danger   { border-color: #ff4e50; }

/* ── History table ───────────────── */
.history-row {
    display: flex; align-items: center; justify-content: space-between;
    background: rgba(255,255,255,0.04);
    border-radius: 10px; padding: .8rem 1.2rem;
    margin: .4rem 0;
    border-left: 4px solid;
    font-size: .88rem;
}
.hist-low      { border-color:#00b09b; }
.hist-moderate { border-color:#ffd200; }
.hist-high     { border-color:#ff4e50; }
.hist-critical { border-color:#900; }

/* ── Sidebar ─────────────────────── */
section[data-testid="stSidebar"] { background: #0d1117 !important; }

/* ── Buttons ─────────────────────── */
div.stButton > button {
    background: linear-gradient(135deg, #ff416c, #ff4b2b) !important;
    color: white !important; border: none !important;
    border-radius: 50px !important;
    padding: .7rem 2rem !important;
    font-weight: 700 !important; font-size: 1rem !important;
    letter-spacing: .5px !important;
    transition: all .3s !important;
    box-shadow: 0 6px 20px rgba(255,65,108,0.35) !important;
}
div.stButton > button:hover {
    transform: scale(1.04) !important;
    box-shadow: 0 8px 28px rgba(255,65,108,0.55) !important;
}

/* ── Expander ────────────────────── */
details summary { font-weight: 600 !important; font-size: .95rem !important; }

/* ── Info box ────────────────────── */
.info-box {
    background: rgba(83,52,131,0.2);
    border: 1px solid rgba(83,52,131,0.5);
    border-radius: 12px;
    padding: 1rem 1.4rem;
    color: #d8b4fe;
    font-size: .9rem;
    line-height: 1.7;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE INITIALISATION
# ─────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "prediction_made" not in st.session_state:
    st.session_state.prediction_made = False
if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ─────────────────────────────────────────────
# LOAD MODEL  (with graceful fallback for demo)
# ─────────────────────────────────────────────
@st.cache_resource
def load_model():
    try:
        model = pickle.load(open("heart_disease_model.pkl", "rb"))
        return model, True
    except FileNotFoundError:
        return None, False

model, model_loaded = load_model()


# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────
def encode_inputs(age, sex_label, cp_label, chol, fbs_label,
                  trestbps, restecg_label, thalach, exang_label,
                  oldpeak, slope_label, ca, thal_label):
    sex       = 1 if sex_label == "Male" else 0
    cp        = {"Typical Angina":0,"Atypical Angina":1,"Non-anginal Pain":2,"Asymptomatic":3}[cp_label]
    fbs       = 1 if fbs_label == "Yes" else 0
    restecg   = {"Normal":0,"ST-T Wave Abnormality":1,"Left Ventricular Hypertrophy":2}[restecg_label]
    exang     = 1 if exang_label == "Yes" else 0
    slope     = {"Upsloping":2,"Flat":1,"Downsloping":0}[slope_label]
    thal      = {"Fixed Defect":1,"Reversible Defect":2,"Normal":3}[thal_label]
    return pd.DataFrame({
        'age':[age],'sex':[sex],'cp':[cp],'trestbps':[trestbps],
        'chol':[chol],'fbs':[fbs],'restecg':[restecg],'thalach':[thalach],
        'exang':[exang],'oldpeak':[oldpeak],'slope':[slope],'ca':[ca],'thal':[thal]
    })


def risk_category(prob):
    if prob < 0.25:   return "Low",      "#00b09b", "risk-low",      "🟢"
    elif prob < 0.50: return "Moderate", "#ffd200", "risk-moderate", "🟡"
    elif prob < 0.75: return "High",     "#ff7043", "risk-high",     "🟠"
    else:             return "Critical", "#c0392b", "risk-critical", "🔴"


def make_gauge(prob):
    color = ["#00b09b","#ffd200","#ff7043","#c0392b"]
    steps = [
        {"range":[0,25],  "color":"rgba(0,176,155,0.15)"},
        {"range":[25,50], "color":"rgba(255,210,0,0.15)"},
        {"range":[50,75], "color":"rgba(255,112,67,0.15)"},
        {"range":[75,100],"color":"rgba(192,57,43,0.15)"},
    ]
    bar_color = "#ff6b9d"
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=round(prob * 100, 1),
        number={"suffix":"%","font":{"size":44,"color":"white","family":"Inter"}},
        delta={"reference":50,"increasing":{"color":"#ff6b9d"},"decreasing":{"color":"#00b09b"}},
        gauge={
            "axis":{"range":[0,100],"tickwidth":1,"tickcolor":"rgba(255,255,255,0.3)",
                    "tickfont":{"color":"rgba(255,255,255,0.5)","size":11}},
            "bar":{"color":bar_color,"thickness":0.28},
            "bgcolor":"rgba(0,0,0,0)",
            "borderwidth":0,
            "steps": steps,
            "threshold":{"line":{"color":"white","width":3},"thickness":0.8,"value":prob*100},
        },
        title={"text":"Heart Disease Risk Score","font":{"size":15,"color":"rgba(255,255,255,0.6)","family":"Inter"}},
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color":"white"},
        height=300,
        margin=dict(l=20,r=20,t=40,b=10),
    )
    return fig


def make_radar(age, chol, trestbps, thalach, oldpeak, ca):
    """Normalised clinical parameter radar chart."""
    # Normalise to 0-100
    age_n      = min(age / 100 * 100, 100)
    chol_n     = min((chol - 100) / 500 * 100, 100)
    trestbps_n = min((trestbps - 80) / 120 * 100, 100)
    thalach_n  = max(100 - (thalach - 60) / 160 * 100, 0)   # lower max HR = worse
    oldpeak_n  = min(oldpeak / 10 * 100, 100)
    ca_n       = ca / 3 * 100

    categories = ["Age Risk","Cholesterol","Blood Pressure","Low Max HR","ST Depression","Vessel Blockage"]
    values     = [age_n, chol_n, trestbps_n, thalach_n, oldpeak_n, ca_n]
    values    += [values[0]]   # close polygon
    categories += [categories[0]]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values, theta=categories,
        fill='toself',
        fillcolor='rgba(255,107,157,0.15)',
        line=dict(color='#ff6b9d', width=2.5),
        name='Patient Profile',
        hovertemplate='<b>%{theta}</b><br>Score: %{r:.1f}/100<extra></extra>'
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True, range=[0,100], tickfont=dict(size=9,color='rgba(255,255,255,0.4)'),
                            gridcolor='rgba(255,255,255,0.1)', linecolor='rgba(255,255,255,0.1)'),
            angularaxis=dict(tickfont=dict(size=11,color='rgba(255,255,255,0.75)'),
                             gridcolor='rgba(255,255,255,0.08)', linecolor='rgba(255,255,255,0.15)')
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        height=340,
        margin=dict(l=60,r=60,t=30,b=30),
    )
    return fig


def make_feature_bar(age, sex, cp, chol, fbs, trestbps, restecg,
                     thalach, exang, oldpeak, slope, ca, thal):
    """Approximate feature importance heuristic (no SHAP needed)."""
    weights = {
        "Age":         age / 120,
        "Sex (Male)":  sex * 0.55,
        "Chest Pain":  cp / 3,
        "Cholesterol": (chol - 100) / 500,
        "Fasting Sugar": fbs * 0.45,
        "Rest BP":     (trestbps - 80) / 120,
        "Rest ECG":    restecg / 2,
        "Max HR":      1 - (thalach / 220),
        "Exer. Angina": exang * 0.7,
        "ST Depression": oldpeak / 10,
        "ST Slope":    (2 - slope) / 2,
        "Vessels Blocked": ca / 3,
        "Thal Result": (thal - 1) / 2,
    }
    df = pd.DataFrame(list(weights.items()), columns=["Feature","Risk Weight"])
    df = df.sort_values("Risk Weight", ascending=True)
    colors = ["#ff6b9d" if v > 0.5 else "#7b68ee" if v > 0.3 else "#00b09b"
              for v in df["Risk Weight"]]
    fig = go.Figure(go.Bar(
        x=df["Risk Weight"], y=df["Feature"],
        orientation='h',
        marker=dict(color=colors, line=dict(width=0)),
        hovertemplate='<b>%{y}</b><br>Risk Weight: %{x:.2f}<extra></extra>',
    ))
    fig.add_vline(x=0.5, line_dash="dot", line_color="rgba(255,255,255,0.3)", line_width=1.5)
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white', family='Inter'),
        height=380,
        margin=dict(l=10,r=20,t=20,b=20),
        xaxis=dict(title="Risk Contribution", range=[0,1],
                   gridcolor='rgba(255,255,255,0.07)', linecolor='rgba(255,255,255,0.1)'),
        yaxis=dict(gridcolor='rgba(0,0,0,0)'),
    )
    return fig


def make_probability_donut(p_disease, p_no_disease):
    fig = go.Figure(go.Pie(
        labels=["Heart Disease", "No Heart Disease"],
        values=[p_disease*100, p_no_disease*100],
        hole=0.62,
        marker=dict(colors=["#ff416c","#00b09b"],
                    line=dict(color='rgba(0,0,0,0)', width=0)),
        textinfo='percent',
        textfont=dict(size=14, color='white'),
        hovertemplate='<b>%{label}</b><br>%{value:.1f}%<extra></extra>',
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white', family='Inter'),
        showlegend=True,
        legend=dict(font=dict(size=12), bgcolor='rgba(0,0,0,0)',
                    orientation='h', y=-0.05),
        height=280,
        margin=dict(l=10,r=10,t=10,b=30),
        annotations=[dict(text=f"{p_disease*100:.0f}%", x=0.5, y=0.5,
                          font=dict(size=28,color='#ff416c',family='Inter',weight=700),
                          showarrow=False)]
    )
    return fig


def health_recommendations(age, sex, chol, trestbps, fbs, exang,
                            oldpeak, ca, thalach, risk_level):
    recs = []
    if chol > 240:
        recs.append(("danger","🔴 High Cholesterol","Your cholesterol is critically high. Consult a cardiologist immediately and consider statin therapy combined with a low-fat diet."))
    elif chol > 200:
        recs.append(("warning","🟡 Borderline Cholesterol","Reduce saturated fats, increase fibre intake, and consider regular lipid panel testing every 6 months."))
    else:
        recs.append(("positive","🟢 Healthy Cholesterol","Your cholesterol levels are within the normal range. Maintain a heart-healthy diet to keep them stable."))

    if trestbps > 140:
        recs.append(("danger","🔴 High Blood Pressure","Hypertension significantly increases heart attack risk. Reduce sodium, exercise regularly, and discuss medication with your doctor."))
    elif trestbps > 120:
        recs.append(("warning","🟡 Elevated Blood Pressure","Pre-hypertension detected. Limit alcohol, maintain healthy weight, and monitor regularly."))

    if fbs == 1:
        recs.append(("danger","🔴 Elevated Blood Sugar","Fasting blood sugar >120 mg/dl suggests diabetes risk. Consult an endocrinologist and adopt a low-glycaemic diet."))

    if exang == 1:
        recs.append(("danger","🔴 Exercise-Induced Angina","This is a significant warning sign. Avoid strenuous activity until cleared by a cardiologist."))

    if oldpeak > 2.0:
        recs.append(("danger","🔴 Significant ST Depression","An Oldpeak value >2.0 indicates possible ischemia. Immediate cardiological evaluation is recommended."))

    if thalach < 100:
        recs.append(("warning","🟡 Low Maximum Heart Rate","Poor cardiac reserve detected. Gradual cardio rehabilitation under medical supervision may help."))

    if ca > 1:
        recs.append(("danger","🔴 Multiple Vessel Blockages","Multiple blocked vessels greatly elevate risk. Discuss angioplasty or bypass surgery options with a specialist."))

    if age > 60 and sex == 1:
        recs.append(("warning","🟡 Age & Gender Risk","Men over 60 face significantly elevated cardiovascular risk. Annual cardiac screenings are strongly advised."))

    if risk_level in ("Low","Moderate"):
        recs.append(("positive","🟢 Lifestyle Maintenance","Aim for 150 min/week of moderate exercise, a Mediterranean diet, ≤7 hours sleep per night, and regular health checks."))

    return recs


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1.2rem 0 1rem 0;'>
        <div style='font-size:3rem;'>❤️</div>
        <div style='font-size:1.1rem; font-weight:700; color:#ff6b9d;'>Cardioguard-AI</div>
        <div style='font-size:.75rem; color:rgba(255,255,255,0.45); margin-top:4px;'>Heart Disease Prediction System</div>
    </div>
    <hr style='border:1px solid rgba(255,255,255,0.08); margin: .5rem 0 1.2rem 0;'>
    """, unsafe_allow_html=True)

    st.markdown("### ⚙️ Settings")
    show_recommendations = st.toggle("Show Health Recommendations", value=True)
    show_feature_chart   = st.toggle("Show Feature Importance", value=True)
    show_radar           = st.toggle("Show Clinical Radar", value=True)
    show_history         = st.toggle("Show Prediction History", value=True)
    auto_preview         = st.toggle("Live Risk Preview", value=True)

    st.markdown("""
    <hr style='border:1px solid rgba(255,255,255,0.08); margin: 1rem 0;'>
    <div style='font-size:.78rem; color:rgba(255,255,255,0.35); line-height:1.8; padding:0 .5rem;'>
    ⚠️ <b style='color:rgba(255,255,255,0.5)'>Disclaimer:</b><br>
    This tool is for educational & informational purposes only. It does not constitute
    medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional.
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.history:
        st.markdown("<hr style='border:1px solid rgba(255,255,255,0.08); margin: 1rem 0;'>", unsafe_allow_html=True)
        if st.button("🗑️ Clear History"):
            st.session_state.history = []
            st.rerun()

    st.markdown(f"""
    <div style='margin-top:1rem; font-size:.72rem; color:rgba(255,255,255,0.2); text-align:center;'>
    v2.0 · {datetime.now().strftime("%d %b %Y")}
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">AI-Powered · Clinical-Grade</div>
    <div class="hero-title">❤️ Heart Disease Risk Predictor</div>
    <p class="hero-subtitle">
        An intelligent clinical decision-support system using machine learning to assess
        cardiovascular risk from 13 key medical biomarkers — providing instant, explainable predictions.
    </p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TOP STATS ROW
# ─────────────────────────────────────────────
mc1, mc2, mc3, mc4 = st.columns(4)
total_preds   = len(st.session_state.history)
high_risk_cnt = sum(1 for h in st.session_state.history if h["risk"] in ("High","Critical"))
avg_risk      = np.mean([h["prob"]*100 for h in st.session_state.history]) if st.session_state.history else 0.0

mc1.markdown(f"""
<div class="metric-card">
    <div class="metric-value" style="color:#ff6b9d;">13</div>
    <div class="metric-label">Clinical Biomarkers</div>
</div>""", unsafe_allow_html=True)

mc2.markdown(f"""
<div class="metric-card">
    <div class="metric-value" style="color:#7b68ee;">{total_preds}</div>
    <div class="metric-label">Predictions This Session</div>
</div>""", unsafe_allow_html=True)

mc3.markdown(f"""
<div class="metric-card">
    <div class="metric-value" style="color:#ff7043;">{high_risk_cnt}</div>
    <div class="metric-label">High/Critical Risk Cases</div>
</div>""", unsafe_allow_html=True)

mc4.markdown(f"""
<div class="metric-card">
    <div class="metric-value" style="color:#00b09b;">{avg_risk:.1f}%</div>
    <div class="metric-label">Avg Session Risk Score</div>
</div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MEDICAL FEATURE EXPLANATION
# ─────────────────────────────────────────────
with st.expander("ℹ️  Medical Feature Guide — click to expand", expanded=False):
    ec1, ec2, ec3 = st.columns(3)
    with ec1:
        st.markdown("""
**👤 Demographics**
- **Age** – Risk rises with arterial stiffening & plaque accumulation
- **Sex** – Males develop CAD earlier; post-menopausal women catch up

**🩺 Chest Pain Types**
- **Typical Angina** – Classic exertional chest pain
- **Atypical Angina** – Unusual pattern, low-moderate CAD link
- **Non-Anginal** – Musculoskeletal or GI origin
- **Asymptomatic** – Silent ischemia, often most dangerous
        """)
    with ec2:
        st.markdown("""
**🧪 Blood Tests**
- **Cholesterol** – LDL drives atherosclerosis; >240 = high risk
- **Fasting Blood Sugar** – >120 mg/dl signals diabetic risk
- **Resting BP** – >140 mmHg = Stage 2 hypertension

**📉 ECG Results**
- **Normal** – No electrical anomalies
- **ST-T Abnormality** – Possible ischemia or LV strain
- **LVH** – Heart working harder than normal
        """)
    with ec3:
        st.markdown("""
**🏃 Stress Test**
- **Max HR** – Lower values indicate poor cardiac reserve
- **Exercise Angina** – Pain on exertion → reduced blood flow
- **ST Depression (Oldpeak)** – >2 mm is clinically significant

**🔬 Advanced Markers**
- **CA (0–3)** – Fluoroscopy-confirmed blocked arteries
- **Thal** – Nuclear perfusion scan result:
  - *Normal*: Healthy flow
  - *Fixed Defect*: Scarred tissue
  - *Reversible Defect*: Stress-induced ischemia
        """)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# INPUT FORM
# ─────────────────────────────────────────────
st.markdown('<div class="section-header">📋 Patient Clinical Data Entry</div>', unsafe_allow_html=True)

with st.form("patient_form"):
    col1, col2, col3 = st.columns(3)

    # ── Column 1 ─────────────────────────────
    with col1:
        st.markdown('<div class="section-header" style="font-size:.95rem;">👤 Demographics</div>', unsafe_allow_html=True)
        age  = st.slider("Age (years)", 18, 100, 52, help="Patient's age in years")
        sex  = st.radio("Biological Sex", ["Male","Female"], horizontal=True)
        st.markdown('<div class="section-header" style="font-size:.95rem;">🧪 Blood Tests</div>', unsafe_allow_html=True)
        chol     = st.slider("Cholesterol (mg/dl)", 100, 600, 213, help="Serum cholesterol level")
        trestbps = st.slider("Resting Blood Pressure (mmHg)", 80, 200, 130, help="Measured at admission")
        fbs      = st.radio("Fasting Blood Sugar > 120 mg/dl", ["No","Yes"], horizontal=True)

    # ── Column 2 ─────────────────────────────
    with col2:
        st.markdown('<div class="section-header" style="font-size:.95rem;">💓 Chest Pain & ECG</div>', unsafe_allow_html=True)
        cp = st.selectbox("Chest Pain Type", ["Typical Angina","Atypical Angina","Non-anginal Pain","Asymptomatic"])
        restecg = st.selectbox("Resting ECG", ["Normal","ST-T Wave Abnormality","Left Ventricular Hypertrophy"])
        st.markdown('<div class="section-header" style="font-size:.95rem;">🏃 Stress Test Results</div>', unsafe_allow_html=True)
        thalach = st.slider("Maximum Heart Rate Achieved", 60, 220, 168, help="Peak HR during stress test")
        exang   = st.radio("Exercise-Induced Angina", ["No","Yes"], horizontal=True)

    # ── Column 3 ─────────────────────────────
    with col3:
        st.markdown('<div class="section-header" style="font-size:.95rem;">📈 Advanced Indicators</div>', unsafe_allow_html=True)
        oldpeak = st.slider("ST Depression (Oldpeak)", 0.0, 10.0, 0.6, step=0.1,
                            help="ST depression induced by exercise relative to rest")
        slope   = st.selectbox("Slope of Peak Exercise ST Segment",
                               ["Upsloping","Flat","Downsloping"])
        ca      = st.select_slider("Major Vessels Coloured by Fluoroscopy",
                                   options=[0,1,2,3], value=0)
        thal    = st.selectbox("Thalassemia / Thallium Test",
                               ["Normal","Fixed Defect","Reversible Defect"])

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("🔍  Analyse & Predict Heart Disease Risk", use_container_width=True)


# ─────────────────────────────────────────────
# LIVE RISK PREVIEW  (sidebar / below form)
# ─────────────────────────────────────────────
def heuristic_risk(age, sex, cp, chol, fbs, trestbps, thalach, exang, oldpeak, ca):
    score = 0
    score += (age - 30) / 70 * 20
    score += 8 if sex == "Male" else 0
    score += {"Typical Angina":5,"Atypical Angina":3,"Non-anginal Pain":1,"Asymptomatic":8}[cp]
    score += max((chol - 200) / 400 * 15, 0)
    score += 5 if fbs == "Yes" else 0
    score += max((trestbps - 120) / 80 * 10, 0)
    score += max((100 - thalach) / 160 * 12, 0)
    score += 10 if exang == "Yes" else 0
    score += oldpeak / 10 * 12
    score += ca / 3 * 15
    return min(score / 100, 1.0)

if auto_preview:
    preview_prob = heuristic_risk(age, sex, cp, chol, fbs, trestbps, thalach, exang, oldpeak, ca)
    rl, rc, rb_class, rb_emoji = risk_category(preview_prob)
    with st.sidebar:
        st.markdown(f"""
        <hr style='border:1px solid rgba(255,255,255,0.08);'>
        <div style='text-align:center; padding:.5rem 0;'>
            <div style='font-size:.75rem; color:rgba(255,255,255,0.4); text-transform:uppercase; letter-spacing:1px; margin-bottom:.5rem;'>Live Risk Preview</div>
            <div class='risk-badge {rb_class}'>{rb_emoji} {rl} Risk</div>
            <div style='font-size:1.8rem; font-weight:800; color:{rc}; margin-top:.6rem;'>{preview_prob*100:.0f}%</div>
            <div style='font-size:.72rem; color:rgba(255,255,255,0.35); margin-top:4px;'>Updates as you adjust inputs</div>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PREDICTION  ENGINE
# ─────────────────────────────────────────────
if submitted:
    input_df = encode_inputs(age, sex, cp, chol, fbs, trestbps,
                              restecg, thalach, exang, oldpeak, slope, ca, thal)
    # Encoded numeric values
    sex_n     = 1 if sex=="Male" else 0
    cp_n      = {"Typical Angina":0,"Atypical Angina":1,"Non-anginal Pain":2,"Asymptomatic":3}[cp]
    fbs_n     = 1 if fbs=="Yes" else 0
    restecg_n = {"Normal":0,"ST-T Wave Abnormality":1,"Left Ventricular Hypertrophy":2}[restecg]
    exang_n   = 1 if exang=="Yes" else 0
    slope_n   = {"Upsloping":2,"Flat":1,"Downsloping":0}[slope]
    thal_n    = {"Fixed Defect":1,"Reversible Defect":2,"Normal":3}[thal]

    if model_loaded:
        prediction  = model.predict(input_df)[0]
        proba       = model.predict_proba(input_df)[0]
        p_disease   = proba[0]
        p_no_disease= proba[1]
    else:
        # Demo mode – heuristic probabilities
        p_disease    = heuristic_risk(age, sex, cp, chol, fbs, trestbps, thalach, exang, oldpeak, ca)
        p_no_disease = 1 - p_disease
        prediction   = 0 if p_disease > 0.5 else 1

    risk_level, risk_color, risk_badge_class, risk_emoji = risk_category(p_disease)

    # Save to session history
    st.session_state.history.append({
        "time":     datetime.now().strftime("%H:%M:%S"),
        "age":      age,
        "sex":      sex,
        "prob":     p_disease,
        "risk":     risk_level,
        "disease":  prediction == 0,
        "color":    risk_color,
    })
    st.session_state.prediction_made = True
    st.session_state.last_result = {
        "p_disease":p_disease,"p_no_disease":p_no_disease,
        "prediction":prediction,"risk_level":risk_level,
        "risk_color":risk_color,"risk_badge_class":risk_badge_class,"risk_emoji":risk_emoji,
        "age":age,"sex":sex_n,"cp":cp_n,"chol":chol,"fbs":fbs_n,
        "trestbps":trestbps,"restecg":restecg_n,"thalach":thalach,"exang":exang_n,
        "oldpeak":oldpeak,"slope":slope_n,"ca":ca,"thal":thal_n,
    }

# ─────────────────────────────────────────────
# RESULTS SECTION
# ─────────────────────────────────────────────
if st.session_state.prediction_made and st.session_state.last_result:
    r = st.session_state.last_result

    st.markdown("<hr style='border:1px solid rgba(255,255,255,0.08); margin:2rem 0 1.5rem 0;'>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">📊 Prediction Results & Analysis</div>', unsafe_allow_html=True)

    # ── Verdict Banner ────────────────────────
    if r["prediction"] == 0:
        st.error(f"""
        ⚠️ **Heart Disease Risk Detected** — Risk Level: **{r['risk_level']}**  
        The model predicts signs consistent with heart disease. Probability: **{r['p_disease']*100:.1f}%**  
        👉 *Please seek immediate medical consultation with a certified cardiologist.*
        """)
    else:
        st.success(f"""
        ✅ **No Heart Disease Detected** — Risk Level: **{r['risk_level']}**  
        The model indicates low probability of heart disease. Probability: **{r['p_disease']*100:.1f}%**  
        👉 *Continue regular health check-ups and maintain a healthy lifestyle.*
        """)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 1: Gauge + Donut + Radar ─────────
    g1, g2, g3 = st.columns([1.2, 0.9, 1.1])

    with g1:
        st.markdown('<div style="font-size:.88rem; font-weight:600; color:rgba(255,255,255,0.6); text-align:center; margin-bottom:.3rem; text-transform:uppercase; letter-spacing:1px;">Risk Score Gauge</div>', unsafe_allow_html=True)
        st.plotly_chart(make_gauge(r["p_disease"]), use_container_width=True, config={"displayModeBar":False})

    with g2:
        st.markdown('<div style="font-size:.88rem; font-weight:600; color:rgba(255,255,255,0.6); text-align:center; margin-bottom:.3rem; text-transform:uppercase; letter-spacing:1px;">Probability Distribution</div>', unsafe_allow_html=True)
        st.plotly_chart(make_probability_donut(r["p_disease"], r["p_no_disease"]),
                        use_container_width=True, config={"displayModeBar":False})

    with g3:
        if show_radar:
            st.markdown('<div style="font-size:.88rem; font-weight:600; color:rgba(255,255,255,0.6); text-align:center; margin-bottom:.3rem; text-transform:uppercase; letter-spacing:1px;">Clinical Risk Profile</div>', unsafe_allow_html=True)
            st.plotly_chart(make_radar(r["age"], r["chol"], r["trestbps"], r["thalach"], r["oldpeak"], r["ca"]),
                            use_container_width=True, config={"displayModeBar":False})

    # ── Row 2: Feature Importance + Risk Breakdown ──
    f1, f2 = st.columns([1.6, 1])

    with f1:
        if show_feature_chart:
            st.markdown('<div class="section-header" style="font-size:.95rem;">🧠 Feature Risk Contribution Analysis</div>', unsafe_allow_html=True)
            st.plotly_chart(make_feature_bar(r["age"],r["sex"],r["cp"],r["chol"],r["fbs"],
                                             r["trestbps"],r["restecg"],r["thalach"],r["exang"],
                                             r["oldpeak"],r["slope"],r["ca"],r["thal"]),
                            use_container_width=True, config={"displayModeBar":False})
            st.markdown("""
            <div class="info-box">
            🔵 <b>Blue</b> bars = Low risk contribution &nbsp;|&nbsp;
            🟣 <b>Purple</b> bars = Moderate contribution &nbsp;|&nbsp;
            🔴 <b>Red</b> bars = High risk contribution<br>
            The dashed line marks the 0.5 high-risk threshold.
            </div>
            """, unsafe_allow_html=True)

    with f2:
        st.markdown('<div class="section-header" style="font-size:.95rem;">📊 Risk Category Breakdown</div>', unsafe_allow_html=True)
        categories_info = [
            ("🟢 Low", "< 25%", "#00b09b", r["p_disease"] < 0.25),
            ("🟡 Moderate", "25–50%", "#ffd200", 0.25 <= r["p_disease"] < 0.50),
            ("🟠 High", "50–75%", "#ff7043", 0.50 <= r["p_disease"] < 0.75),
            ("🔴 Critical", "≥ 75%", "#c0392b", r["p_disease"] >= 0.75),
        ]
        for label, prange, color, active in categories_info:
            bg = f"rgba({','.join(str(int(color.lstrip('#')[i:i+2],16)) for i in (0,2,4))},0.2)" if active else "rgba(255,255,255,0.03)"
            border = f"2px solid {color}" if active else "2px solid rgba(255,255,255,0.06)"
            tick = "✓ Current" if active else ""
            st.markdown(f"""
            <div style='border-radius:12px; padding:.9rem 1.2rem; margin:.4rem 0;
                        background:{bg}; border:{border};
                        display:flex; justify-content:space-between; align-items:center;'>
                <span style='font-weight:600; color:{"white" if active else "rgba(255,255,255,0.4)"};'>{label}</span>
                <span style='font-size:.78rem; color:rgba(255,255,255,0.5);'>{prange}</span>
                <span style='font-size:.78rem; color:{color}; font-weight:700;'>{tick}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        # Risk badge
        st.markdown(f"""
        <div style='text-align:center; padding:1rem;
                    background:linear-gradient(135deg,rgba(255,255,255,0.06),rgba(255,255,255,0.02));
                    border-radius:16px; border:1px solid rgba(255,255,255,0.1);'>
            <div style='font-size:.75rem; color:rgba(255,255,255,0.4); text-transform:uppercase;
                        letter-spacing:1px; margin-bottom:.5rem;'>Overall Assessment</div>
            <span class='risk-badge {r["risk_badge_class"]}'>{r["risk_emoji"]} {r["risk_level"]} Risk</span>
            <div style='font-size:2.2rem; font-weight:800; color:{r["risk_color"]}; margin-top:.6rem;'>
                {r["p_disease"]*100:.1f}%
            </div>
            <div style='font-size:.78rem; color:rgba(255,255,255,0.4); margin-top:4px;'>Probability of Heart Disease</div>
        </div>
        """, unsafe_allow_html=True)

    # ── Health Recommendations ───────────────
    if show_recommendations:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">💡 Personalised Health Recommendations</div>', unsafe_allow_html=True)

        recs = health_recommendations(r["age"], r["sex"], r["chol"], r["trestbps"],
                                      r["fbs"], r["exang"], r["oldpeak"], r["ca"],
                                      r["thalach"], r["risk_level"])
        rc1, rc2 = st.columns(2)
        for i, (level, title, body) in enumerate(recs):
            col = rc1 if i % 2 == 0 else rc2
            with col:
                st.markdown(f"""
                <div class='rec-card rec-{level}'>
                    <div style='font-weight:700; font-size:.95rem; margin-bottom:.4rem;'>{title}</div>
                    <div style='font-size:.85rem; color:rgba(255,255,255,0.72); line-height:1.6;'>{body}</div>
                </div>
                """, unsafe_allow_html=True)

    # ── Patient Summary Card ─────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📄  Detailed Patient Report — click to expand", expanded=False):
        rep1, rep2, rep3 = st.columns(3)
        fields = [
            ("Age",              f"{r['age']} yrs",            "#7b68ee"),
            ("Sex",              "Male" if r['sex'] else "Female", "#7b68ee"),
            ("Chest Pain",       cp,                           "#ff7043"),
            ("Cholesterol",      f"{r['chol']} mg/dl",         "#ffd200"),
            ("Resting BP",       f"{r['trestbps']} mmHg",      "#ffd200"),
            ("Fasting Sugar",    "Yes" if r['fbs'] else "No",  "#ffd200"),
            ("Resting ECG",      restecg,                      "#00b09b"),
            ("Max Heart Rate",   f"{r['thalach']} bpm",        "#00b09b"),
            ("Exercise Angina",  "Yes" if r['exang'] else "No","#ff4e50"),
            ("ST Depression",    f"{r['oldpeak']}",            "#ff4e50"),
            ("ST Slope",         slope,                        "#ff6b9d"),
            ("Vessels Blocked",  str(r['ca']),                 "#ff6b9d"),
            ("Thal Result",      thal,                         "#c084fc"),
        ]
        for i, (lbl, val, col) in enumerate(fields):
            target_col = [rep1, rep2, rep3][i % 3]
            target_col.markdown(f"""
            <div style='background:rgba(255,255,255,0.04); border-radius:10px;
                        padding:.7rem 1rem; margin:.3rem 0;
                        border-left:3px solid {col};'>
                <div style='font-size:.72rem; color:rgba(255,255,255,0.4);
                            text-transform:uppercase; letter-spacing:.5px;'>{lbl}</div>
                <div style='font-size:1.05rem; font-weight:700; color:white; margin-top:2px;'>{val}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style='background:rgba(255,65,108,0.1); border:1px solid rgba(255,65,108,0.3);
                    border-radius:14px; padding:1.2rem 1.6rem; text-align:center;'>
            <span style='font-size:1.3rem; font-weight:800;
                         color:{"#ff4e50" if r["prediction"]==0 else "#00b09b"};'>
                {"⚠️ Heart Disease Risk Detected" if r["prediction"]==0 else "✅ No Heart Disease Detected"}
            </span>
            &nbsp;&nbsp;
            <span class='risk-badge {r["risk_badge_class"]}'>{r["risk_emoji"]} {r["risk_level"]} Risk — {r["p_disease"]*100:.1f}%</span>
            <div style='font-size:.78rem; color:rgba(255,255,255,0.4); margin-top:.5rem;'>
                Generated on {datetime.now().strftime("%d %B %Y at %H:%M")}  ·  Cardioguard-AI v2.0
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PREDICTION HISTORY
# ─────────────────────────────────────────────
if show_history and st.session_state.history:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">📜 Session Prediction History</div>', unsafe_allow_html=True)

    # Trend chart
    if len(st.session_state.history) > 1:
        hist_df = pd.DataFrame(st.session_state.history)
        hist_df["index"] = range(1, len(hist_df)+1)
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Scatter(
            x=hist_df["index"], y=hist_df["prob"]*100,
            mode='lines+markers',
            line=dict(color='#ff6b9d', width=3),
            marker=dict(size=10, color=hist_df["color"], line=dict(color='white', width=2)),
            fill='tozeroy', fillcolor='rgba(255,107,157,0.08)',
            hovertemplate='<b>Prediction #%{x}</b><br>Risk: %{y:.1f}%<extra></extra>',
            name='Risk Score',
        ))
        fig_hist.add_hline(y=50, line_dash="dot", line_color="rgba(255,255,255,0.2)",
                           annotation_text="50% threshold", annotation_font_size=10)
        fig_hist.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white', family='Inter'),
            height=200, margin=dict(l=10,r=10,t=10,b=10),
            xaxis=dict(title="Prediction #", gridcolor='rgba(255,255,255,0.06)',
                       tickmode='linear', tick0=1, dtick=1),
            yaxis=dict(title="Risk %", range=[0,100], gridcolor='rgba(255,255,255,0.06)'),
            showlegend=False,
        )
        st.plotly_chart(fig_hist, use_container_width=True, config={"displayModeBar":False})

    # History rows
    for i, h in enumerate(reversed(st.session_state.history), 1):
        badge_class = f"hist-{h['risk'].lower()}"
        disease_str = "⚠️ Disease Detected" if h["disease"] else "✅ No Disease"
        st.markdown(f"""
        <div class='history-row {badge_class}'>
            <span style='color:rgba(255,255,255,0.4); font-size:.8rem;'>#{len(st.session_state.history)-i+1}</span>
            <span><b style='color:white;'>Age {h['age']}</b> &nbsp;·&nbsp; {h['sex']}</span>
            <span style='color:{h["color"]}; font-weight:700;'>{h["risk"]} Risk</span>
            <span style='color:rgba(255,255,255,0.7);'>{h["prob"]*100:.1f}%</span>
            <span style='color:rgba(255,255,255,0.65);'>{disease_str}</span>
            <span style='color:rgba(255,255,255,0.3); font-size:.78rem;'>{h["time"]}</span>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align:center; padding:2rem; background:rgba(255,255,255,0.02);
            border-radius:16px; border:1px solid rgba(255,255,255,0.06);'>
    <div style='font-size:1.5rem; margin-bottom:.5rem;'>❤️</div>
    <div style='font-size:.85rem; color:rgba(255,255,255,0.35); line-height:1.8;'>
        <b style='color:rgba(255,255,255,0.6);'>Cardioguard-AI Heart Disease Prediction System v2.0</b><br>
        Built with Streamlit · Plotly · scikit-learn &nbsp;|&nbsp; 
        For educational purposes only — not a substitute for medical advice.<br>
        © 2025 Cardioguard-AI · Always consult a qualified healthcare professional.
    </div>
</div>
""", unsafe_allow_html=True)
