import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from utils.helpers import predict_price, format_inr, get_encoders, get_df
import plotly.graph_objects as go

# Hide deploy button & improve mobile
st.markdown("""
<style>
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
.stDeployButton { display: none !important; }

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.5rem; }
    .stButton > button { padding: 0.6rem 1.5rem !important; font-size: 0.9rem !important; }
    .metric-card { padding: 1.2rem 1rem !important; }
    .metric-value { font-size: 1.8rem !important; }
    h1, h2 { font-size: 1.5rem !important; }
    [data-testid="stSidebar"] { width: 100% !important; }
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="HomeSage – Price Predictor", page_icon="🏠", layout="wide")

# ── Hide Deploy Button & Mobile Responsive ──────────────────────────────────
st.markdown("""
<style>
/* Hide deploy button and toolbar */
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
div[data-testid="stBaseButton-secondary"] { display: none !important; }

/* Mobile responsive */
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.5rem; }
    .stButton > button { padding: 0.6rem 1.5rem !important; font-size: 0.9rem !important; }
    .metric-card { padding: 1.2rem 1rem !important; margin-bottom: 1rem !important; }
    .metric-value { font-size: 1.8rem !important; }
    h1, h2 { font-size: 1.5rem !important; }
    [data-testid="stSidebar"] { width: 100% !important; }
    .stSelectbox, .stNumberInput { min-height: 50px; }
}

/* Tablet optimizations */
@media (max-width: 1024px) {
    [data-testid="stMainBlockContainer"] { padding: 1.5rem; }
}
</style>
""", unsafe_allow_html=True)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --gold: #C9A96E;
    --dark: #0D1117;
    --card: #161B22;
    --border: #30363D;
    --text: #E6EDF3;
    --muted: #8B949E;
    --accent: #00D9FF;
}

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0D1117 0%, #1a1f26 100%) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stSidebar"] { 
    background: linear-gradient(180deg, #0A0E14 0%, #151a22 100%) !important; 
    border-right: 2px solid var(--gold); 
}
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: var(--gold) !important; text-shadow: 0 2px 8px rgba(201,169,110,0.2); }
.stSelectbox > div, .stNumberInput > div, .stSlider { border-color: var(--gold) !important; background: #1E2A38 !important; }
.stButton > button {
    background: linear-gradient(135deg, #C9A96E, #A67C52) !important;
    color: #0D1117 !important;
    font-weight: 700 !important;
    border: 2px solid #C9A96E !important;
    padding: 0.75rem 2.5rem !important;
    border-radius: 12px !important;
    font-size: 1rem !important;
    letter-spacing: 1px;
    width: 100%;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(201,169,110,0.3) !important;
}
.stButton > button:hover { 
    opacity: 0.9 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(201,169,110,0.5) !important;
}
.metric-card {
    background: linear-gradient(135deg, #1E2A38 0%, #161B22 100%);
    border: 2px solid var(--gold);
    border-radius: 16px;
    padding: 2rem 1.5rem;
    text-align: center;
    box-shadow: 0 8px 24px rgba(201,169,110,0.15);
}
.metric-value { font-size: 2.5rem; font-weight: 700; color: #F0D9B5; font-family: 'Playfair Display', serif; }
.metric-label { color: var(--muted); font-size: 0.9rem; margin-top: 8px; text-transform: uppercase; letter-spacing: 1px; }
.section-divider { border-top: 2px solid var(--gold); margin: 2.5rem 0; opacity: 0.5; }
.input-label { color: var(--gold); font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 8px; }
</style>
""", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("# 🔍 Price Predictor")
st.markdown("*Enter property details below to get an AI-powered price estimate.*")
st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

st.markdown("""
<style>
/* shared animation helpers */
.hs-reveal{opacity:0;will-change:transform,opacity;}
.hs-reveal.is-visible{animation:hs-reveal 0.75s ease-out forwards;}
@keyframes hs-reveal{from{opacity:0;transform:translateY(14px);filter:blur(6px);}to{opacity:1;transform:translateY(0);filter:blur(0);}}
.hs-hero-float{animation:hs-float 5s ease-in-out infinite;}
@keyframes hs-float{0%{transform:translateY(0);}50%{transform:translateY(-6px);}100%{transform:translateY(0);}}
</style>
<script>
(function(){
  const root = document;
  const els = root.querySelectorAll('.hs-reveal');
  const io = new IntersectionObserver((entries)=>{entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-visible'); io.unobserve(e.target);}})},{threshold:0.15});
  els.forEach(el=>io.observe(el));
})();
</script>
""", unsafe_allow_html=True)


encoders = get_encoders()
df_data  = get_df()

sector_options  = list(encoders["sector"].classes_)
ptype_options   = list(encoders["property_type"].classes_)
facing_options  = list(encoders["facing"].classes_)
furnish_options = list(encoders["furnishing_status"].classes_)

# ── Input Form ──────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='hs-reveal'><span>### 📍 Location & Type</span></div>", unsafe_allow_html=True)
    sector   = st.selectbox("Sector / Location", sector_options)

    ptype    = st.selectbox("Property Type",     ptype_options)
    bhk      = st.selectbox("BHK",               [1, 2, 3, 4, 5])

with col2:
    st.markdown("<div class='hs-reveal'><span>### 📐 Size & Condition</span></div>", unsafe_allow_html=True)
    area     = st.number_input("Built-up Area (sqft)", min_value=300, max_value=10000, value=1200, step=50)

    age      = st.number_input("Age of Property (years)", min_value=0, max_value=50, value=5)
    floor    = st.number_input("Floor Number", min_value=0, max_value=50, value=3)

with col3:
    st.markdown("<div class='hs-reveal'><span>### ✨ Features</span></div>", unsafe_allow_html=True)
    total_floors  = st.number_input("Total Floors in Building", min_value=1, max_value=60, value=10)

    facing        = st.selectbox("Facing", facing_options)
    furnishing    = st.selectbox("Furnishing Status", furnish_options)
    num_amenities = st.slider("Number of Amenities", 1, 10, 5)

st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

if st.button("🏷️ Predict Price"):
    with st.spinner("Calculating..."):
        pred, low, high = predict_price(
            sector, ptype, bhk, area, facing, furnishing,
            age, floor, total_floors, num_amenities
        )

    st.markdown("### 💰 Estimated Price")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{format_inr(low)}</div>
            <div class="metric-label">Lower Estimate</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="metric-card" style="border-color:#C9A96E">
            <div class="metric-value">{format_inr(pred)}</div>
            <div class="metric-label">Best Estimate ⭐</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{format_inr(high)}</div>
            <div class="metric-label">Upper Estimate</div>
        </div>""", unsafe_allow_html=True)

    # Gauge chart
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pred / 1e5,
        title={"text": "Price in Lakhs (₹)", "font": {"color": "#C9A96E", "size": 16}},
        gauge={
            "axis": {"range": [0, max(pred * 1.5 / 1e5, 100)]},
            "bar": {"color": "#C9A96E"},
            "bgcolor": "#161B22",
            "bordercolor": "#30363D",
            "steps": [
                {"range": [0, low / 1e5],  "color": "#0D1117"},
                {"range": [low / 1e5, high / 1e5], "color": "#1C2730"},
            ],
            "threshold": {"line": {"color": "#C9A96E", "width": 4}, "value": pred / 1e5}
        },
        number={"suffix": " L", "font": {"color": "#E6EDF3", "size": 28}},
    ))
    fig.update_layout(
        paper_bgcolor="#0D1117", plot_bgcolor="#0D1117",
        font_color="#E6EDF3", height=300, margin=dict(t=60, b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

    # Price per sqft
    ppsqft = pred / area
    st.info(f"📐 Price per sqft: **₹{ppsqft:,.0f}** &nbsp;|&nbsp; 📦 Total Area: **{area} sqft** &nbsp;|&nbsp; 🏢 {ptype} · {bhk}BHK · {sector}")
