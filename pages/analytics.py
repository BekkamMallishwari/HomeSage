import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from utils.helpers import get_df, format_inr

# Hide deploy button & mobile responsive
st.markdown("""
<style>
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
div[data-testid="stBaseButton-secondary"] { display: none !important; }

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.5rem; }
    .stButton > button { padding: 0.6rem 1.5rem !important; font-size: 0.9rem !important; }
    .kpi-card { padding: 1rem !important; margin-bottom: 0.5rem !important; }
    .kpi-val { font-size: 1.4rem !important; }
    h1, h2, h3 { font-size: 1.3rem !important; }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&display=swap');
:root { --gold:#C9A96E; --dark:#0D1117; --card:#161B22; --border:#30363D; --text:#E6EDF3; --muted:#8B949E; }
html,body,[data-testid="stAppViewContainer"]{ background:linear-gradient(135deg,#0D1117 0%,#1a1f26 100%)!important; color:var(--text)!important; font-family:'DM Sans',sans-serif; }
[data-testid="stSidebar"]{ background:linear-gradient(180deg,#0A0E14 0%,#151a22 100%)!important; border-right:2px solid var(--gold); }
h1,h2,h3{ font-family:'Playfair Display',serif!important; color:var(--gold)!important; text-shadow:0 2px 8px rgba(201,169,110,0.2); }
.stButton>button{ background:linear-gradient(135deg,#C9A96E,#A67C52)!important; color:#0D1117!important; font-weight:700!important; border:2px solid #C9A96E!important; padding:.6rem 2rem!important; border-radius:12px!important; box-shadow:0 4px 15px rgba(201,169,110,0.3)!important; transition:all .3s!important; }
.stButton>button:hover{ opacity:.9!important; transform:translateY(-2px)!important; box-shadow:0 6px 20px rgba(201,169,110,0.5)!important; }
.kpi-card{ background:linear-gradient(135deg,#1E2A38 0%,#161B22 100%); border:2px solid var(--gold); border-radius:16px; padding:1.5rem; text-align:center; box-shadow:0 8px 24px rgba(201,169,110,0.15); }
.kpi-val{ font-size:2rem; font-weight:700; color:#F0D9B5; font-family:'Playfair Display',serif; }
.kpi-lbl{ color:var(--muted); font-size:.9rem; margin-top:8px; text-transform:uppercase; letter-spacing:1px; }
</style>
""", unsafe_allow_html=True)

df = get_df()

COLORS = {
    "Flat": "#C9A96E", "Villa": "#E8C89A", "Builder Floor": "#A67C52",
    "Penthouse": "#F0D9B5", "Studio": "#7A5C3A"
}
PALETTE = ["#C9A96E","#A67C52","#E8C89A","#7A5C3A","#F0D9B5","#6B4C2A","#D4B483"]
CHART_BG = "#0D1117"
PAPER_BG = "#0D1117"
FONT_CLR = "#E6EDF3"
GRID_CLR = "#1E252E"

def styled_fig(fig, height=400):
    fig.update_layout(
        paper_bgcolor=PAPER_BG, plot_bgcolor=CHART_BG,
        font_color=FONT_CLR, height=height,
        margin=dict(t=40, b=30, l=10, r=10),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)"),
        xaxis=dict(gridcolor=GRID_CLR, linecolor=GRID_CLR),
        yaxis=dict(gridcolor=GRID_CLR, linecolor=GRID_CLR),
    )
    return fig

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("# 📊 Analytics Dashboard")
st.markdown("*Explore market trends, price distributions, and property insights.*")

st.markdown("""
<style>
.hs-reveal{opacity:0;will-change:transform,opacity;}
.hs-reveal.is-visible{animation:hs-reveal 0.75s ease-out forwards;}
@keyframes hs-reveal{from{opacity:0;transform:translateY(14px);filter:blur(6px);}to{opacity:1;transform:translateY(0);filter:blur(0);}}
</style>
<script>
(function(){
  const els = document.querySelectorAll('.hs-reveal');
  const io = new IntersectionObserver((entries)=>{entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-visible'); io.unobserve(e.target);}})},{threshold:0.15});
  els.forEach(el=>io.observe(el));
})();
</script>
""", unsafe_allow_html=True)


# ── Filters ─────────────────────────────────────────────────────────────────
with st.expander("🔧 Filters", expanded=False):
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        sel_types = st.multiselect("Property Type", df["property_type"].unique(), default=list(df["property_type"].unique()))
    with fc2:
        bhk_range = st.slider("BHK Range", 1, 5, (1, 5))
    with fc3:
        price_range = st.slider("Price Range (₹ Lakhs)", 0, int(df["price"].max() / 1e5), (0, int(df["price"].max() / 1e5)))

mask = (
    df["property_type"].isin(sel_types) &
    df["bhk"].between(*bhk_range) &
    df["price"].between(price_range[0] * 1e5, price_range[1] * 1e5)
)
dff = df[mask]

# ── KPI Cards ───────────────────────────────────────────────────────────────
st.markdown("### 📈 Market Snapshot")
k1, k2, k3, k4, k5 = st.columns(5)
kpis = [
    (format_inr(dff["price"].mean()),        "Avg. Price"),
    (f"₹{dff['price_per_sqft'].mean():,.0f}","Avg. ₹/sqft"),
    (f"{len(dff):,}",                        "Listings"),
    (format_inr(dff["price"].median()),      "Median Price"),
    (f"{dff['bhk'].mode()[0]} BHK",          "Most Common"),
]
for col, (val, lbl) in zip([k1, k2, k3, k4, k5], kpis):
    with col:
        st.markdown(f'<div class="kpi-card hs-reveal"><div class="kpi-val">{val}</div><div class="kpi-lbl">{lbl}</div></div>', unsafe_allow_html=True)


st.markdown("---")

# ── Row 1: Sector Avg Price + BHK Pie ───────────────────────────────────────
r1c1, r1c2 = st.columns([2, 1])

with r1c1:
    st.markdown("<div class='hs-reveal'>#### 🗺️ Average Price by Sector (Top 20)</div>", unsafe_allow_html=True)

    sec_avg = dff.groupby("sector")["price"].mean().sort_values(ascending=False).head(20).reset_index()
    fig_bar = px.bar(
        sec_avg, x="sector", y="price",
        color="price", color_continuous_scale=["#3A2810", "#C9A96E", "#F0D9B5"],
        labels={"price": "Avg Price (₹)", "sector": "Sector"}
    )
    fig_bar.update_traces(marker_line_width=0)
    fig_bar.update_coloraxes(showscale=False)
    st.plotly_chart(styled_fig(fig_bar), use_container_width=True)

with r1c2:
    st.markdown("<div class='hs-reveal'>#### 🏘️ BHK Distribution</div>", unsafe_allow_html=True)

    bhk_cnt = dff["bhk"].value_counts().reset_index()
    bhk_cnt.columns = ["BHK", "Count"]
    fig_pie = px.pie(
        bhk_cnt, names="BHK", values="Count",
        color_discrete_sequence=PALETTE,
        hole=0.45
    )
    fig_pie.update_traces(textfont_color="#0D1117", pull=[0.05]*len(bhk_cnt))
    st.plotly_chart(styled_fig(fig_pie, height=380), use_container_width=True)

# ── Row 2: Area vs Price Scatter + Price Distribution ───────────────────────
r2c1, r2c2 = st.columns(2)

with r2c1:
    st.markdown("#### 📐 Built-up Area vs Price")
    fig_scatter = px.scatter(
        dff, x="built_up_area", y="price",
        color="property_type",
        color_discrete_map=COLORS,
        opacity=0.7,
        labels={"built_up_area": "Area (sqft)", "price": "Price (₹)"},
        hover_data=["sector", "bhk", "furnishing_status"]
    )
    if len(dff) > 1:
        x_vals = dff["built_up_area"].values
        y_vals = dff["price"].values
        fit = np.polyfit(x_vals, y_vals, 1)
        fit_line = np.poly1d(fit)(np.linspace(x_vals.min(), x_vals.max(), 50))
        fig_scatter.add_traces(go.Scatter(
            x=np.linspace(x_vals.min(), x_vals.max(), 50),
            y=fit_line,
            mode="lines",
            line=dict(color="#C9A96E", width=3),
            name="Trendline"
        ))
    st.plotly_chart(styled_fig(fig_scatter), use_container_width=True)

with r2c2:
    st.markdown("#### 💰 Price Distribution by Type")
    fig_box = px.box(
        dff, x="property_type", y="price",
        color="property_type",
        color_discrete_map=COLORS,
        labels={"price": "Price (₹)", "property_type": "Type"}
    )
    fig_box.update_traces(marker_color=None)
    st.plotly_chart(styled_fig(fig_box), use_container_width=True)

# ── Row 3: Furnishing heatmap + Age vs Price ────────────────────────────────
r3c1, r3c2 = st.columns(2)

with r3c1:
    st.markdown("#### 🪑 Avg Price: BHK × Furnishing")
    pivot = dff.pivot_table(index="bhk", columns="furnishing_status", values="price", aggfunc="mean")
    fig_heat = px.imshow(
        pivot / 1e5,
        color_continuous_scale=["#0D1117", "#3A2810", "#C9A96E"],
        labels=dict(color="₹ Lakhs"),
        text_auto=".0f"
    )
    fig_heat.update_traces(textfont_color="#0D1117")
    st.plotly_chart(styled_fig(fig_heat, height=350), use_container_width=True)

with r3c2:
    st.markdown("#### 🏚️ Age of Property vs Price/sqft")
    fig_age = px.scatter(
        dff, x="age_of_property", y="price_per_sqft",
        color="property_type", color_discrete_map=COLORS,
        opacity=0.6,
        labels={"age_of_property": "Age (years)", "price_per_sqft": "₹/sqft"}
    )
    if len(dff) > 1:
        x_vals = dff["age_of_property"].values
        y_vals = dff["price_per_sqft"].values
        fit = np.polyfit(x_vals, y_vals, 1)
        fit_line = np.poly1d(fit)(np.linspace(x_vals.min(), x_vals.max(), 50))
        fig_age.add_traces(go.Scatter(
            x=np.linspace(x_vals.min(), x_vals.max(), 50),
            y=fit_line,
            mode="lines",
            line=dict(color="#C9A96E", width=3),
            name="Trendline"
        ))
    st.plotly_chart(styled_fig(fig_age), use_container_width=True)

# ── Row 4: Facing impact + Amenity count vs price ───────────────────────────
r4c1, r4c2 = st.columns(2)

with r4c1:
    st.markdown("#### 🧭 Avg Price by Facing Direction")
    facing_avg = dff.groupby("facing")["price"].mean().reset_index().sort_values("price", ascending=True)
    fig_facing = px.bar(
        facing_avg, x="price", y="facing", orientation="h",
        color="price", color_continuous_scale=["#3A2810", "#C9A96E"],
        labels={"price": "Avg Price (₹)", "facing": "Facing"}
    )
    fig_facing.update_coloraxes(showscale=False)
    st.plotly_chart(styled_fig(fig_facing, height=320), use_container_width=True)

with r4c2:
    st.markdown("#### 🎯 Amenities Count vs Avg Price")
    am_avg = dff.groupby("num_amenities")["price"].mean().reset_index()
    fig_am = px.line(
        am_avg, x="num_amenities", y="price",
        markers=True,
        labels={"num_amenities": "No. of Amenities", "price": "Avg Price (₹)"},
        color_discrete_sequence=["#C9A96E"]
    )
    fig_am.update_traces(line_width=3, marker_size=10)
    st.plotly_chart(styled_fig(fig_am, height=320), use_container_width=True)

# ── Raw Data Table ───────────────────────────────────────────────────────────
with st.expander("📋 Raw Data Table"):
    disp = dff[["property_id","sector","property_type","bhk","built_up_area",
                "furnishing_status","age_of_property","price","price_per_sqft"]].copy()
    disp["price"]         = disp["price"].apply(format_inr)
    disp["price_per_sqft"]= disp["price_per_sqft"].apply(lambda x: f"₹{x:,.0f}")
    st.dataframe(disp.reset_index(drop=True), use_container_width=True)
