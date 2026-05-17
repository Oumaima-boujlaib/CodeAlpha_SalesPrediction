import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="Sales Prediction",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# LOAD MODEL
# =========================
@st.cache_resource
def load_model():
    return pickle.load(open("models/model.pkl", "rb"))

model = load_model()

# =========================
# SESSION STATE
# =========================
if "history" not in st.session_state:
    st.session_state.history = []
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

# =========================
# CSS (inchangé)
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
@import url('https://fonts.cdnfonts.com/css/sf-pro-display');

*, html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

:root {
    --bg-primary: #0f0f23;
    --bg-secondary: rgba(20, 20, 40, 0.8);
    --bg-card: rgba(255, 255, 255, 0.05);
    --bg-card-hover: rgba(255, 255, 255, 0.1);
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --border: rgba(255, 255, 255, 0.1);
    --accent: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --accent-blue: #3b82f6;
    --accent-green: #10b981;
    --accent-orange: #f59e0b;
    --shadow: 0 20px 25px -5px rgba(0, 0,0, 0.3), 0 10px 10px -5px rgba(0, 0,0, 0.2);
}

.light-theme {
    --bg-primary: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    --bg-secondary: rgba(255, 255, 255, 0.9);
    --bg-card: rgba(255, 255, 255, 0.85);
    --bg-card-hover: rgba(255, 255, 255, 0.95);
    --text-primary: #1e293b;
    --text-secondary: #475569;
    --text-muted: #64748b;
    --border: rgba(0, 0, 0, 0.08);
    --shadow: 0 20px 25px -5px rgba(0, 0,0, 0.1), 0 10px 10px -5px rgba(0, 0,0, 0.08);
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}
@keyframes shimmer {
    0% { background-position: -468px 0; }
    100% { background-position: 468px 0; }
}

.stApp {
    background: var(--bg-primary);
    min-height: 100vh;
    animation: fadeInUp 0.8s ease-out;
}

#MainMenu, footer, header { visibility: hidden !important; }

.block-container {
    padding-top: 1rem !important;
    max-width: 1100px;
    animation: fadeInUp 0.6s ease-out;
}

.header-container {
    background: var(--bg-card);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 2rem;
    margin-bottom: 2rem;
    box-shadow: var(--shadow);
    animation: fadeInUp 0.8s ease-out;
}
.page-title {
    font-size: 2.5rem;
    font-weight: 800;
    background: var(--accent);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.02em;
}
.page-subtitle {
    font-size: 1.1rem;
    color: var(--text-secondary);
    font-weight: 400;
    margin: 0;
}

.metric-row, .controls-card, .result-card, .history-card {
    background: var(--bg-card);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.5rem;
    box-shadow: var(--shadow);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}
.metric-row:hover, .controls-card:hover, .result-card:hover, .history-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 25px 50px -12px rgba(0,0,0,0.25);
    border-color: rgba(255,255,255,0.2);
}

.metric-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
    margin-bottom: 2rem;
}
.metric-card {
    text-align: center;
    padding: 1.5rem 1rem;
    border-radius: 16px;
    background: rgba(255,255,255,0.08);
    transition: all 0.3s ease;
    animation: float 6s ease-in-out infinite;
}
.metric-card:hover {
    background: rgba(255,255,255,0.15);
    transform: scale(1.02);
}
.metric-label {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-bottom: 0.5rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.metric-value {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0;
}
.metric-value.blue { color: #60a5fa; text-shadow: 0 0 20px rgba(96, 165, 250, 0.5); }
.metric-value.green { color: #34d399; text-shadow: 0 0 20px rgba(52, 211, 153, 0.5); }
.metric-value.orange { color: #fbbf24; text-shadow: 0 0 20px rgba(251, 191, 36, 0.5); }

.section-label {
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 1.5rem;
    position: relative;
}
.section-label::after {
    content: '';
    position: absolute;
    bottom: -4px;
    left: 0;
    width: 40px;
    height: 2px;
    background: var(--accent);
    border-radius: 2px;
}

[data-testid="stSlider"] {
    margin: 1rem 0;
}
[data-testid="stSlider"] label {
    font-size: 0.95rem;
    color: var(--text-primary);
    font-weight: 500;
}

.stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 16px !important;
    padding: 1rem 2rem !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    width: 100% !important;
    position: relative;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: var(--shadow);
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 30px 60px -12px rgba(102, 126, 234, 0.6) !important;
}
.stButton > button:active {
    transform: translateY(0) scale(0.98) !important;
}

.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    border-radius: 12px;
    font-size: 0.85rem;
    font-weight: 600;
    backdrop-filter: blur(10px);
}
.badge-green { 
    background: rgba(16, 185, 129, 0.2); 
    color: #10b981; 
    border: 1px solid rgba(16, 185, 129, 0.3);
}
.badge-orange { 
    background: rgba(245, 158, 11, 0.2); 
    color: #f59e0b; 
    border: 1px solid rgba(245, 158, 11, 0.3);
}
.badge-red { 
    background: rgba(239, 68, 68, 0.2); 
    color: #ef4444; 
    border: 1px solid rgba(239, 68, 68, 0.3);
}

.history-row {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1rem;
    border-radius: 12px;
    margin-bottom: 0.5rem;
    background: rgba(255,255,255,0.03);
    transition: all 0.3s ease;
    font-size: 0.9rem;
}
.history-row:hover {
    background: rgba(255,255,255,0.1);
    transform: translateX(8px);
}
.history-time { 
    color: var(--text-muted); 
    font-family: 'SF Pro Display', monospace;
    min-width: 45px;
}
.history-sales { 
    font-weight: 700; 
    color: var(--text-primary); 
    margin-left: auto;
}

@media (max-width: 768px) {
    .metric-row { grid-template-columns: 1fr; gap: 1rem; }
    .page-title { font-size: 2rem; }
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎨 Theme")
    if st.button("☀️ Light Mode" if st.session_state.theme == "dark" else "🌙 Dark Mode"):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        st.rerun()
    
    if st.session_state.theme == "light":
        st.markdown('<style>.light-theme {}</style>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.title("⚙️ Settings")
    st.success(f"📊 Predictions: **{len(st.session_state.history)}**")
    if st.button("🔄 Reset History"):
        st.session_state.history = []
        st.rerun()

# =========================
# HEADER
# =========================
st.markdown('''
<div class="header-container">
    <h1 class="page-title">📈 Sales Predictor Pro</h1>
    <p class="page-subtitle">Advanced sales predictions based on your advertising budgets</p>
</div>
''', unsafe_allow_html=True)

# =========================
# SLIDERS
# =========================
with st.container():
    st.markdown('<div class="controls-card"><div class="section-label">🎯 Advertising Budgets</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        tv = st.slider("📺 TV", 0.0, 300.0, 150.0, step=1.0, 
                      help="TV budget in thousands of $")
    with col2:
        radio = st.slider("📻 Radio", 0.0, 50.0, 25.0, step=0.5,
                         help="Radio budget in thousands of $")
    with col3:
        newspaper = st.slider("📰 Newspaper", 0.0, 120.0, 30.0, step=1.0,
                             help="Newspaper budget in thousands of $")

    st.markdown('</div>', unsafe_allow_html=True)

total_budget = tv + radio + newspaper

# =========================
# LIVE METRICS
# =========================
st.markdown(f"""
<div class="metric-row">
    <div class="metric-card">
        <div class="metric-label">📺 TV</div>
        <div class="metric-value blue">${tv:.0f}k</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">📻 Radio</div>
        <div class="metric-value green">${radio:.1f}k</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">📰 Newspaper</div>
        <div class="metric-value orange">${newspaper:.0f}k</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">💰 Total</div>
        <div class="metric-value">${total_budget:.0f}k</div>
    </div>
</div>
""", unsafe_allow_html=True)

# =========================
# PREDICT BUTTON
# =========================
if st.button("🚀 **RUN PREDICTION**", type="primary"):
    with st.spinner("🔮 Analyzing..."):
        time.sleep(1.2)

        input_data = pd.DataFrame({
            "TV": [tv],
            "Radio": [radio],
            "Newspaper": [newspaper]
        })
        prediction = model.predict(input_data)[0]

    roi = round(prediction / total_budget * 100, 1) if total_budget > 0 else 0

    if prediction < 10:
        category = "Low Sales"
        badge_class = "badge-red"
        emoji = "🔻"
    elif prediction < 18:
        category = "Medium Sales"
        badge_class = "badge-orange"
        emoji = "⚖️"
    else:
        category = "High Sales"
        badge_class = "badge-green"
        emoji = "🚀"

    st.markdown(f"""
    <div class="result-card">
        <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:1.5rem;">
            <h3 style="margin:0; font-size:1.3rem; font-weight:700; color:var(--text-primary);">🎯 Results</h3>
            <span class="badge {badge_class}">{emoji} {category}</span>
        </div>
        <div class="metric-row">
            <div class="metric-card">
                <div class="metric-label">📈 Predicted Sales</div>
                <div class="metric-value blue">${prediction:.1f}k</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">📊 ROI</div>
                <div class="metric-value green">{roi:.1f}x</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">💰 Invested</div>
                <div class="metric-value">{total_budget:.0f}k</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    fig = go.Figure(go.Bar(
        x=["📺 TV", "📻 Radio", "📰 Newspaper"],
        y=[tv, radio, newspaper],
        marker_color=["#60a5fa", "#34d399", "#fbbf24"],
        text=[f"${tv:.0f}k", f"${radio:.1f}k", f"${newspaper:.0f}k"],
        textposition="outside",
        hovertemplate='<b>%{x}</b><br>Budget: $%{y:.1f}k<extra></extra>'
    ))
    fig.update_layout(
        title="📊 Budget Distribution",
        title_font=dict(size=16, family="Inter", color="var(--text-primary)"),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=50, b=30, l=20, r=20),
        height=320,
        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.1)",
            ticksuffix="k",
            tickfont=dict(size=12, color="var(--text-secondary)"),
        ),
        xaxis=dict(tickfont=dict(size=13, color="var(--text-primary)")),
        showlegend=False,
        font=dict(color="var(--text-primary)")
    )
    st.plotly_chart(fig, use_container_width=True)

    st.session_state.history.insert(0, {
        "time": datetime.now().strftime("%H:%M"),
        "tv": tv, "radio": radio, "newspaper": newspaper,
        "sales": prediction, "roi": roi, "category": category
    })
    st.session_state.history = st.session_state.history[:10]

# =========================
# HISTORY
# =========================
st.markdown('<div class="history-card">', unsafe_allow_html=True)
st.markdown('<div style="margin-bottom:1.5rem;"><h3 class="section-label" style="margin:0;">📋 Recent History</h3></div>', unsafe_allow_html=True)

if not st.session_state.history:
    st.markdown('<div style="text-align:center; padding:2rem; color:var(--text-muted);">✨ No predictions yet</div>', unsafe_allow_html=True)
else:
    for h in st.session_state.history:
        st.markdown(f"""
        <div class="history-row">
            <span class="history-time">{h['time']}</span>
            <span>TV ${h['tv']:.0f}k</span>
            <span style="color:var(--text-muted);">·</span>
            <span>Radio ${h['radio']:.1f}k</span>
            <span style="color:var(--text-muted);">·</span>
            <span>Newspaper ${h['newspaper']:.0f}k</span>
            <span class="history-sales">{h['sales']:.1f}k</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)