import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__))))

import streamlit as st

# ── Page Configuration ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="HomeSage",
    layout="wide",
    page_icon="🏠",
    initial_sidebar_state="expanded",
)

# Theme state (default: dark)
if "hs_theme" not in st.session_state:
    st.session_state["hs_theme"] = "dark"

theme_btn = st.sidebar.button(
    "Toggle Theme 🌗",
    use_container_width=True,
)
if theme_btn:
    st.session_state["hs_theme"] = "light" if st.session_state["hs_theme"] == "dark" else "dark"

st.markdown(
    f"<script>window.__hsTheme = '{st.session_state['hs_theme']}';</script>",
    unsafe_allow_html=True,
)


# Apply theme attribute on document
st.markdown(
    """
<script>
(function(){
  const theme = window.__hsTheme || 'dark';
  document.documentElement.setAttribute('data-theme', theme);
})();
</script>
""",
    unsafe_allow_html=True,
)




# ── Hide Deploy Button & Mobile Responsive ──────────────────────────────────
st.markdown("""
<style>
/* Theme toggle */
:root{ --hs-bg:#0D1117; --hs-surface:#161B22; --hs-text:#E6EDF3; --hs-muted:#8B949E; --hs-border:#30363D; --hs-gold:#C9A96E; }
[data-theme='light']{ --hs-bg:#F7F7F8; --hs-surface:#FFFFFF; --hs-text:#0D1117; --hs-muted:#4B5563; --hs-border:#E5E7EB; --hs-gold:#A67C52; }

/* Hide deploy button and toolbar */
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
div[data-testid="stBaseButton-secondary"] { display: none !important; }

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --gold: #C9A96E;
    --dark: #0D1117;
    --card: #161B22;
    --border: #30363D;
    --text: #E6EDF3;
    --muted: #8B949E;
}


    font-family: 'DM Sans', sans-serif;
}

/* Force dark/white text across Streamlit containers (fix theme not applying) */
[data-testid="stMainBlockContainer"],
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"],
[data-testid="stAppViewContainer"],
.block-container,
.main,
section {
  background: transparent !important;
  color: #FFFFFF !important;
}


[data-testid="stMainBlockContainer"] *,
[data-testid="stVerticalBlock"] *,
[data-testid="stHorizontalBlock"] *,
.block-container * {
  color: var(--hs-text) !important;
}


/* ── Animations (no content change) ───────────────────────────── */
@keyframes hs-float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
    100% { transform: translateY(0px); }
}

@keyframes hs-reveal {
    from { opacity: 0; transform: translateY(14px); filter: blur(6px); }
    to { opacity: 1; transform: translateY(0px); filter: blur(0px); }
}

.hs-anim-float { animation: hs-float 4.5s ease-in-out infinite; }

.hs-reveal {
    opacity: 0;
    will-change: transform, opacity;
}

.hs-reveal.is-visible {
    animation: hs-reveal 0.75s ease-out forwards;
}

.hs-stagger > * { opacity: 0; }


[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0A0E14 0%, #151a22 100%) !important;
    border-right: 2px solid var(--hs-gold);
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

/* Mobile Responsive */
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.5rem; }
    .stButton > button { padding: 0.6rem 1.5rem !important; font-size: 0.9rem !important; }
    h1, h2 { font-size: 1.5rem !important; }
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar Navigation ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏠 HomeSage")
    st.markdown("### *Smart Real Estate Intelligence*")
    st.markdown("---")
    
    selected = st.radio(
        "Navigate",
        ["🏠 Home (Website)", "🔍 Price Predictor", "📊 Analytics Dashboard", "🧠 Recommendations"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.caption("© 2024 HomeSage · Smart Real Estate")
    st.caption("AI-powered property valuation & recommendations")

# ── App Info Panel ───────────────────────────────────────────────────────────
# Bind IntersectionObserver once so right/landing blocks animate on scroll
st.markdown(
    """
<script>
(function(){
  const els = document.querySelectorAll('.hs-reveal');
  if(!els.length) return;
  if(window.__hsRevealBound) return;
  window.__hsRevealBound = true;

  const io = new IntersectionObserver((entries)=>{
    entries.forEach(e=>{
      if(e.isIntersecting){
        e.target.classList.add('is-visible');
        io.unobserve(e.target);
      }
    })
  }, {threshold: 0.15});

  els.forEach(el=>io.observe(el));
})();
</script>
""",
    unsafe_allow_html=True,
)

col_main, col_side = st.columns([3, 1], gap="large")
with col_main:
    st.markdown(
        "<div class='hs-reveal hs-anim-float'>"
        "<h3 style='margin-top:0;margin-bottom:8px;'>Welcome to HomeSage</h3>"

        "<div style='opacity:0.95;'>"
        "HomeSage combines intelligent price prediction, real estate analytics, and personalized property recommendations to help you make confident decisions."
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

# App at a glance
with col_side:
    st.markdown(
        "<div class='hs-reveal' style='background:#161B22; border:1px solid #C9A96E; border-radius:16px; padding:18px;'>"
        "<h3 style='color:#C9A96E; margin-bottom:12px;'>App at a glance</h3>"
        "<ul style='color:#E6EDF3; padding-left:18px; line-height:1.7;'>"
        "<li>Fast value estimates</li>"
        "<li>Market trend insights</li>"
        "<li>Smart recommendations</li>"
        "<li>Built for modern home search</li>"
        "</ul></div>",
        unsafe_allow_html=True,
    )


# ── Load Page Modules ──────────────────────────────────────────────────────────
if selected == "🏠 Home (Website)":
    # HomeSafe-style website (animated). Keep other app sections unchanged.

    st.markdown(
        """
        <div class='hs-reveal' style='padding:18px 16px 6px 16px; text-align:center;'>
          <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:30px; font-weight:700; letter-spacing:.3px;'>HomeSafe</div>
          <div style='margin-top:6px; color:var(--hs-text); opacity:.85; font-size:14px;'>Smart Real Estate Intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Top navigation strip (static, only visual)
    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:8px;'>
          <div style='display:flex; gap:22px; justify-content:center; flex-wrap:wrap; color:var(--hs-text); opacity:.9; font-size:14px;'>
            <span>Home</span>
            <span>How It Works</span>
            <span>Coverage Plans</span>
            <span>More</span>
          </div>
          <div style='margin-top:6px; text-align:center; color:var(--hs-text); opacity:.95; font-weight:700;'>1-800-856-4414</div>
          <div style='margin-top:10px; max-width:1080px; margin-left:auto; margin-right:auto; display:flex; gap:12px; justify-content:center; flex-wrap:wrap;'>
            <div style='border:1px solid var(--hs-gold); border-radius:14px; padding:10px 16px; background:rgba(0,0,0,.12); color:var(--hs-text); font-weight:600;'>Get Free Quote</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Hero + right callout row
    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:18px; max-width:1180px; margin-left:auto; margin-right:auto;'>
          <div style='display:flex; gap:18px; align-items:stretch; flex-wrap:wrap;'>
            <div style='flex:1 1 520px; min-width:320px; padding:18px; border:1px solid var(--hs-border); border-radius:18px; background:linear-gradient(135deg, rgba(22,27,34,1) 0%, rgba(13,17,23,1) 100%);'>
              <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:34px; font-weight:800; line-height:1.15;'>Keep the Comfort, Ditch the Repair Bills.</div>
              <div style='margin-top:12px; color:var(--hs-text); opacity:.9; font-size:15px; line-height:1.6;'>Your air conditioning, refrigerator, washer, and other major systems keep your life running—and when they break, the costs add up fast. With HomeSafe, you’re covered.</div>
              <div style='margin-top:14px; display:flex; gap:10px; flex-wrap:wrap;'>
                <div style='border:1px solid var(--hs-gold); border-radius:999px; padding:8px 14px; font-weight:700; font-size:13px;'>Highly customizable plans</div>
                <div style='border:1px solid var(--hs-gold); border-radius:999px; padding:8px 14px; font-weight:700; font-size:13px;'>Trusted, local pre-screened technicians</div>
                <div style='border:1px solid var(--hs-gold); border-radius:999px; padding:8px 14px; font-weight:700; font-size:13px;'>Easy, flexible payment terms</div>
                <div style='border:1px solid var(--hs-gold); border-radius:999px; padding:8px 14px; font-weight:700; font-size:13px;'>30-day money-back guarantee</div>
              </div>
              <div style='margin-top:16px; display:flex; gap:12px; align-items:center; flex-wrap:wrap;'>
                <div style='padding:12px 18px; border-radius:14px; background:linear-gradient(135deg, var(--hs-gold) 0%, #A67C52 100%); color:var(--hs-surface); font-weight:900;'>Lock in your monthly rate today!</div>
              </div>
            </div>

            <div style='flex:0 0 360px; min-width:320px; padding:18px; border:1px solid var(--hs-gold); border-radius:18px; background:rgba(22,27,34,.6);'>
              <div style='font-weight:900; font-size:16px;'>Get Your Free Customized Quote</div>
              <div style='margin-top:6px; color:var(--hs-muted); font-size:13px;'>Step 1 of 2 · Tell us about your home</div>
              <div style='margin-top:14px; border-top:1px solid rgba(201,169,110,.25); padding-top:14px;'>
                <div style='color:var(--hs-gold); font-weight:800; font-size:12px; text-transform:uppercase; letter-spacing:.9px;'>Address</div>
                <div style='margin-top:8px; height:36px; border-radius:12px; border:1px solid rgba(201,169,110,.35);'></div>
                <div style='display:flex; gap:10px; margin-top:12px; flex-wrap:wrap;'>
                  <div style='flex:1; min-width:120px;'>
                    <div style='color:var(--hs-gold); font-weight:800; font-size:12px; text-transform:uppercase; letter-spacing:.9px;'>City</div>
                    <div style='margin-top:8px; height:36px; border-radius:12px; border:1px solid rgba(201,169,110,.35);'></div>
                  </div>
                  <div style='flex:1; min-width:120px;'>
                    <div style='color:var(--hs-gold); font-weight:800; font-size:12px; text-transform:uppercase; letter-spacing:.9px;'>State</div>
                    <div style='margin-top:8px; height:36px; border-radius:12px; border:1px solid rgba(201,169,110,.35);'></div>
                  </div>
                </div>
                <div style='margin-top:12px;'>
                  <div style='color:var(--hs-gold); font-weight:800; font-size:12px; text-transform:uppercase; letter-spacing:.9px;'>Zip Code</div>
                  <div style='margin-top:8px; height:36px; border-radius:12px; border:1px solid rgba(201,169,110,.35);'></div>
                </div>
                <div style='margin-top:14px; display:flex; gap:10px; align-items:center;'>
                  <div style='flex:1; height:42px; display:flex; align-items:center; justify-content:center; border-radius:14px; border:1px solid var(--hs-gold); background:rgba(0,0,0,.12); font-weight:900;'>Next</div>
                </div>
                <div style='margin-top:14px; color:var(--hs-muted); font-size:12px; line-height:1.6;'>Questions? Talk with an agent at:<br/><span style='color:var(--hs-text); font-weight:900;'>1-800-856-4414</span></div>
                <div style='margin-top:10px; color:var(--hs-muted); font-size:12px;'>Secure. Free. Easy-to-use.</div>
              </div>
            </div>
          </div>
        </div>
        <div class='hs-reveal' style='margin-top:18px; max-width:1180px; margin-left:auto; margin-right:auto;'>
          <div style='display:flex; gap:14px; flex-wrap:wrap;'>
            <div style='flex:1; min-width:210px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Trusted Techs</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.85; font-size:13px;'>Thousands of pre-screened technicians.</div>
            </div>
            <div style='flex:1; min-width:210px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>24/7 Claims</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.85; font-size:13px;'>File a claim online, anytime.</div>
            </div>
            <div style='flex:1; min-width:210px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Flexible Payments</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.85; font-size:13px;'>Your home. Your terms.</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # How it works (3 steps)
    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:26px; max-width:1180px; margin-left:auto; margin-right:auto;'>
          <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:24px; font-weight:800;'>How your coverage with HomeSafe works</div>
          <div style='margin-top:6px; color:var(--hs-text); opacity:.85;'>Protect your home with a HomeSafe warranty and save thousands of dollars on repair bills.</div>
          <div style='margin-top:18px; display:flex; gap:16px; flex-wrap:wrap;'>
            <div style='flex:1; min-width:320px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900; color:var(--hs-gold);'>1. Customize your plan</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.9; font-size:13px;'>Tell us about your home. Work with HomeSafe to select a customized plan. A specialist will assist you.</div>
            </div>
            <div style='flex:1; min-width:320px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900; color:var(--hs-gold);'>2. Request service anytime</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.9; font-size:13px;'>We'll be there for you! When a system or appliance breaks down, request service or file a claim online—24/7.</div>
            </div>
            <div style='flex:1; min-width:320px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900; color:var(--hs-gold);'>3. Schedule your repair</div>
              <div style='margin-top:6px; color:var(--hs-text); opacity:.9; font-size:13px;'>Technicians you can trust. Submit a request and we’ll help schedule a trusted pre-screened pro.</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Testimonials / claims cards (placeholder layout matching your blocks)
    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:26px; max-width:1180px; margin-left:auto; margin-right:auto;'>
          <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:24px; font-weight:800;'>Yeah, we cover that</div>
          <div style='margin-top:6px; color:var(--hs-text); opacity:.85;'>Real customer claim highlights (sample layout).</div>
          <div style='margin-top:18px; display:flex; gap:14px; flex-wrap:wrap;'>
            <div style='flex:1; min-width:300px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Refrigerator</div>
              <div style='margin-top:8px; color:var(--hs-text); opacity:.9; font-size:13px;'>Customer's fridge died… we covered the rescue.</div>
              <div style='margin-top:12px; display:flex; gap:10px; flex-wrap:wrap;'>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Total Repair Bill<br/><b>$399.19</b></div>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Claim Paid Amount<br/><b>$299.19</b></div>
              </div>
              <div style='margin-top:10px; color:var(--hs-muted); font-size:12px;'>Real customer claim from 03/2025</div>
            </div>
            <div style='flex:1; min-width:300px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Air Conditioning Unit</div>
              <div style='margin-top:8px; color:var(--hs-text); opacity:.9; font-size:13px;'>A/C stopped working during a heat wave.</div>
              <div style='margin-top:12px; display:flex; gap:10px; flex-wrap:wrap;'>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Total Repair Bill<br/><b>$1,038.79</b></div>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Claim Paid Amount<br/><b>$938.79</b></div>
              </div>
              <div style='margin-top:10px; color:var(--hs-muted); font-size:12px;'>Real customer claim from 09/2024</div>
            </div>
            <div style='flex:1; min-width:300px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Electric Range</div>
              <div style='margin-top:8px; color:var(--hs-text); opacity:.9; font-size:13px;'>Stove stopped working — we helped cover the repair.</div>
              <div style='margin-top:12px; display:flex; gap:10px; flex-wrap:wrap;'>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Total Repair Bill<br/><b>$545.00</b></div>
                <div style='padding:10px 12px; border-radius:14px; background:rgba(0,0,0,.14); border:1px solid rgba(201,169,110,.25);'>Claim Paid Amount<br/><b>$445.00</b></div>
              </div>
              <div style='margin-top:10px; color:var(--hs-muted); font-size:12px;'>Real customer claim from 01/2025</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Agents + CTA + FAQ (compact)
    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:28px; max-width:1180px; margin-left:auto; margin-right:auto;'>
          <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:24px; font-weight:800;'>Ready to talk?</div>
          <div style='margin-top:6px; color:var(--hs-text); opacity:.85;'>Our agents are here to help.</div>
          <div style='margin-top:14px; display:flex; gap:14px; flex-wrap:wrap;'>
            <div style='flex:1; min-width:260px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Agent 1</div>
              <div style='margin-top:8px; height:44px; border-radius:999px; border:1px solid rgba(201,169,110,.25);'></div>
            </div>
            <div style='flex:1; min-width:260px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Agent 2</div>
              <div style='margin-top:8px; height:44px; border-radius:999px; border:1px solid rgba(201,169,110,.25);'></div>
            </div>
            <div style='flex:1; min-width:260px; padding:16px; border:1px solid rgba(201,169,110,.25); border-radius:18px; background:rgba(22,27,34,.35);'>
              <div style='font-weight:900;'>Agent 3</div>
              <div style='margin-top:8px; height:44px; border-radius:999px; border:1px solid rgba(201,169,110,.25);'></div>
            </div>
          </div>
          <div style='margin-top:16px; padding:14px 16px; border-radius:18px; border:1px solid rgba(201,169,110,.25); background:rgba(0,0,0,.12);'>
            <div style='font-weight:900;'>Monday – Friday: 6:00AM – 5:00PM MST</div>
            <div style='margin-top:6px; color:var(--hs-muted);'>Saturday: 7:00AM – 2:00PM MST</div>
            <div style='margin-top:10px; font-weight:900;'>1-800-856-4414</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class='hs-reveal' style='margin-top:22px; max-width:1180px; margin-left:auto; margin-right:auto; padding-bottom:26px;'>
          <div style='font-family:"Playfair Display"; color:var(--hs-gold); font-size:20px; font-weight:800;'>Frequently Asked Questions</div>
          <div style='margin-top:12px; display:grid; grid-template-columns: 1fr; gap:10px;'>
            <div style='padding:12px 14px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <b>What does a HomeSafe warranty cover?</b><div style='margin-top:8px; color:var(--hs-text); opacity:.85; font-size:13px;'>HomeSafe offers coverage for major systems and appliances. See what systems are covered.</div>
            </div>
            <div style='padding:12px 14px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <b>How is it different than home insurance?</b><div style='margin-top:8px; color:var(--hs-text); opacity:.85; font-size:13px;'>HomeSafe is a service contract designed to help with repair bills—insurance generally protects against certain losses.</div>
            </div>
            <div style='padding:12px 14px; border:1px solid rgba(201,169,110,.25); border-radius:16px; background:rgba(22,27,34,.35);'>
              <b>Do I need an inspection or maintenance records?</b><div style='margin-top:8px; color:var(--hs-text); opacity:.85; font-size:13px;'>Requirements vary by program. A specialist can guide you.</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

elif selected == "🔍 Price Predictor":
    import pages.price_predictor as page
elif selected == "📊 Analytics Dashboard":
    import pages.analytics as page
else:  # Recommendations
    import pages.recommendations as page
