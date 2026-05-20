import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
from utils.helpers import get_df, get_recommendations, format_inr

# Hide deploy button & mobile responsive
st.markdown("""
<style>
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
div[data-testid="stBaseButton-secondary"] { display: none !important; }

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.5rem; }
    .stButton > button { padding: 0.6rem 1.5rem !important; font-size: 0.9rem !important; width: 100% !important; }
    .prop-card { padding: 1.2rem 1rem !important; }
    .prop-price { font-size: 1.5rem !important; }
    h1, h2 { font-size: 1.3rem !important; }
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
.stButton>button{ background:linear-gradient(135deg,#C9A96E,#A67C52)!important; color:#0D1117!important; font-weight:700!important; border:2px solid #C9A96E!important; padding:.6rem 2rem!important; border-radius:12px!important; width:100%; box-shadow:0 4px 15px rgba(201,169,110,0.3)!important; transition:all .3s ease!important; }
.stButton>button:hover{ opacity:.9!important; transform:translateY(-2px)!important; box-shadow:0 6px 20px rgba(201,169,110,0.5)!important; }
.prop-card{ background:linear-gradient(135deg,#1E2A38 0%,#161B22 100%); border:2px solid var(--border); border-radius:16px; padding:1.6rem; margin-bottom:1.2rem; transition:all .3s ease; box-shadow:0 4px 12px rgba(0,0,0,0.3); }
.prop-card:hover{ border-color:var(--gold); box-shadow:0 8px 24px rgba(201,169,110,0.25); }
.prop-price{ font-size:1.8rem; font-weight:700; color:#F0D9B5; font-family:'Playfair Display',serif; }
.prop-sub{ color:var(--muted); font-size:.9rem; margin-top:6px; }
.tag{ display:inline-block; background:linear-gradient(135deg,#2a3a4a 0%,#1E2A38 100%); border:1px solid var(--gold); border-radius:20px; padding:4px 12px; font-size:.8rem; margin:3px; color:var(--text); font-weight:500; }
.match-badge{ float:right; background:linear-gradient(135deg,#C9A96E,#A67C52); color:#0D1117; font-weight:700; border-radius:20px; padding:4px 14px; font-size:.85rem; box-shadow:0 2px 8px rgba(201,169,110,0.3); }
</style>
""", unsafe_allow_html=True)

df = get_df()

st.markdown("# 🧠 Property Recommendations")
st.markdown("*Select a reference property and we'll find the best matches using cosine similarity.*")
st.markdown("---")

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


# ── Search / Filter to pick reference property ───────────────────────────────
st.markdown("### 🔎 Find Your Reference Property")
c1, c2, c3 = st.columns(3)
with c1:
    f_sector = st.selectbox("Filter by Sector", ["All"] + sorted(df["sector"].unique()))
with c2:
    f_type   = st.selectbox("Filter by Type",   ["All"] + sorted(df["property_type"].unique()))
with c3:
    f_bhk    = st.selectbox("Filter by BHK",    ["All"] + sorted(df["bhk"].unique()))

filt = df.copy()
if f_sector != "All": filt = filt[filt["sector"] == f_sector]
if f_type   != "All": filt = filt[filt["property_type"] == f_type]
if f_bhk    != "All": filt = filt[filt["bhk"] == f_bhk]

if len(filt) == 0:
    st.warning("No properties match the selected filters.")
    st.stop()

prop_options = filt.apply(
    lambda r: f"{r['property_id']} — {r['property_type']} {r['bhk']}BHK | {r['sector']} | {format_inr(r['price'])}",
    axis=1
).tolist()

selected_label = st.selectbox("Select Property", prop_options)
selected_id    = selected_label.split(" — ")[0]
top_n          = st.slider("Number of Recommendations", 3, 15, 5)

if st.button("🔍 Find Similar Properties"):
    ref = df[df["property_id"] == selected_id].iloc[0]

    # Show reference property
    st.markdown("<div class='hs-reveal'>### 📌 Reference Property</div>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="prop-card hs-reveal" style="border-color:#C9A96E">

        <span class="match-badge">📌 REFERENCE</span>
        <div class="prop-price">{format_inr(ref['price'])}</div>
        <div class="prop-sub">{ref['property_type']} · {ref['bhk']}BHK · {ref['sector']}</div>
        <div style="margin-top:10px">
            <span class="tag">📐 {ref['built_up_area']} sqft</span>
            <span class="tag">🪑 {ref['furnishing_status']}</span>
            <span class="tag">🏚️ {ref['age_of_property']}yr old</span>
            <span class="tag">🧭 {ref['facing']}</span>
            <span class="tag">🎯 {ref['num_amenities']} amenities</span>
            <span class="tag">₹ {ref['price_per_sqft']:,.0f}/sqft</span>
        </div>
        <div style="margin-top:8px; color:#8B949E; font-size:.82rem">🏠 {ref['amenities']}</div>
    </div>
    """, unsafe_allow_html=True)

    # Get recommendations
    recs = get_recommendations(selected_id, top_n=top_n)
    st.markdown(f"<div class='hs-reveal'>### 🏆 Top {len(recs)} Similar Properties</div>", unsafe_allow_html=True)


    for _, row in recs.iterrows():
        price_diff = row["price"] - ref["price"]
        diff_str   = f"+{format_inr(abs(price_diff))}" if price_diff > 0 else f"-{format_inr(abs(price_diff))}"
        diff_color = "#E05C5C" if price_diff > 0 else "#4CAF50"

        st.markdown(f"""
        <div class="prop-card hs-reveal">

            <div class="prop-price">{format_inr(row['price'])}
                <span style="font-size:.85rem; color:{diff_color}; font-family:'DM Sans',sans-serif; margin-left:8px">{diff_str}</span>
            </div>
            <div class="prop-sub">{row['property_type']} · {row['bhk']}BHK · {row['sector']} · ID: {row['property_id']}</div>
            <div style="margin-top:10px">
                <span class="tag">📐 {row['built_up_area']} sqft</span>
                <span class="tag">🪑 {row['furnishing_status']}</span>
                <span class="tag">🏚️ {row['age_of_property']}yr old</span>
                <span class="tag">🧭 {row['facing']}</span>
                <span class="tag">🎯 {row['num_amenities']} amenities</span>
                <span class="tag">₹ {row['price_per_sqft']:,.0f}/sqft</span>
            </div>
            <div style="margin-top:8px; color:#8B949E; font-size:.82rem">🏠 {row['amenities']}</div>
        </div>
        """, unsafe_allow_html=True)

    # Comparison chart
    st.markdown("### 📊 Price Comparison")
    comp = pd.concat([ref.to_frame().T, recs], ignore_index=True)
    comp["label"] = comp.apply(
        lambda r: f"{'⭐ REF' if r['property_id']==selected_id else r['property_id']}\n{r['bhk']}BHK", axis=1
    )
    comp["color"] = comp["property_id"].apply(lambda x: "#C9A96E" if x == selected_id else "#A67C52")

    fig = px.bar(
        comp, x="label", y="price",
        color="property_id",
        color_discrete_sequence=["#C9A96E"] + ["#4A6080"] * len(recs),
        labels={"price": "Price (₹)", "label": "Property"}
    )
    fig.update_layout(
        paper_bgcolor="#0D1117", plot_bgcolor="#0D1117",
        font_color="#E6EDF3", showlegend=False, height=350,
        margin=dict(t=20, b=20),
        xaxis=dict(gridcolor="#1E252E"), yaxis=dict(gridcolor="#1E252E")
    )
    st.plotly_chart(fig, use_container_width=True)
