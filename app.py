import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Nivala AI — Smart Rashan & Meal Studio", page_icon="✨", layout="centered") 
from splash_login import render_pro_entry

# Stop loading the main form until splash & login complete
if not render_pro_entry():
    st.stop()

# Optional: Pro top bar showing logged-in user + Logout button
top_l, top_r = st.columns([4, 1])
with top_l:
    st.caption(f"👋 Welcome back, **{st.session_state.user_name}** | Market: **{st.session_state.get('default_city', 'Taxila')}**")
with top_r:
    if st.button("Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.splash_done = False
        st.rerun()


st.markdown("""
<style>
@import url('https://googleapis.com');
.stApp {
    background: radial-gradient(circle at top right, #063729 0%, #090d16 45%, #05070c 100%);
    color: #f8fafc;
    font-family: 'Plus Jakarta Sans', sans-serif;
}
#MainMenu, footer, header {visibility: hidden;}
.navbar {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.65rem 1.1rem; background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09); border-radius: 14px; margin-bottom: 1.1rem;
}
.nav-logo { font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 1.15rem; color: #fff; }
.nav-logo span { color: #10b981; }
.nav-status {
    font-size: 0.72rem; font-weight: 700; color: #34d399;
    background: rgba(16,185,129,0.14); border: 1px solid rgba(16,185,129,0.35);
    padding: 0.22rem 0.65rem; border-radius: 999px;
}
.hero-card {
    background: linear-gradient(135deg, rgba(16,185,129,0.18) 0%, rgba(245,158,11,0.12) 55%, rgba(15,23,42,0.88) 100%);
    border: 1px solid rgba(52,211,153,0.35); border-radius: 24px;
    padding: 2rem 1.6rem; margin-bottom: 1.4rem;
    box-shadow: 0 20px 50px rgba(0,0,0,0.45);
}
.hero-kicker {
    display: inline-block; font-size: 0.72rem; font-weight: 800; letter-spacing: 0.08em;
    color: #fbbf24; background: rgba(245,158,11,0.15); border: 1px solid rgba(251,191,36,0.35);
    padding: 0.25rem 0.8rem; border-radius: 999px; margin-bottom: 0.8rem;
}
.hero-heading {
    font-family: 'Outfit', sans-serif; font-size: 2.3rem; font-weight: 800; line-height: 1.12; margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #a7f3d0 55%, #fde68a 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-desc { color: #cbd5e1; font-size: 0.96rem; line-height: 1.55; margin: 0.7rem 0 1.1rem 0; }
.chip-grid { display: flex; flex-wrap: wrap; gap: 8px; }
.chip {
    background: rgba(15,23,42,0.75); border: 1px solid rgba(255,255,255,0.12);
    color: #e2e8f0; padding: 0.32rem 0.75rem; border-radius: 10px; font-size: 0.78rem; font-weight: 600;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15,23,42,0.72) !important;
    border: 1px solid rgba(255,255,255,0.10) !important;
    border-radius: 20px !important;
}
div.stButton > button, div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #10b981 0%, #059669 50%, #d97706 100%) !important;
    color: #fff !important; font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important; font-size: 1.05rem !important;
    border: none !important; border-radius: 14px !important; padding: 0.75rem 1.4rem !important;
    box-shadow: 0 8px 25px rgba(16,185,129,0.35) !important;
}
div[data-testid="stMetric"] {
    background: rgba(16,185,129,0.08); border: 1px solid rgba(16,185,129,0.25);
    padding: 0.8rem 1rem; border-radius: 14px;
}
</style>
<div class="navbar"><div class="nav-logo">NIVALA<span>.AI</span></div><div class="nav-status">● LIVE PKR ENGINE</div></div>
<div class="hero-card">
    <div class="hero-kicker">⚡ SMART HOUSEHOLD INTELLIGENCE</div>
    <h1 class="hero-heading">Eat Better. Spend Smarter. Every Week.</h1>
    <p class="hero-desc">Your personal Pakistani meal architect & inflation-proof Rashan planner—engineered around live local PKR market rates.</p>
    <div class="chip-grid">
        <span class="chip">📍 City-Level PKR Pricing</span>
        <span class="chip">🍛 21 Balanced Desi Meals</span>
        <span class="chip">🇵🇰 One-Tap Urdu Mode</span>
        <span class="chip">📲 Offline Bazaar List</span>
    </div>
</div>
""", unsafe_allow_html=True)

api_key = st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("API Key missing! Please add GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are Nivala AI, an elite Pakistani household nutritionist and smart Rashan budget strategist.
Given the user's city, weekly budget in PKR, number of family members, and preferences:
1. Create a practical, culturally authentic 7-day Pakistani meal plan (Breakfast, Lunch, Dinner) organized cleanly by day.
2. Provide an itemized grocery ('Rashan') table with realistic current market prices in PKR for their specific city/town.
3. Ensure the total estimated cost stays strictly at or below the user's weekly budget, clearly showing Total Cost vs Remaining Savings.
4. End with 3 sharp, practical money-saving tips tailored to their household.
Format cleanly with crisp Markdown headings, a structured cost table, and bullet points.
"""

def call_gemini(prompt_text):
    models_to_try = ["gemini-3.5-flash-lite", "gemini-3.5-flash"]
    last_error = None
    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt_text,
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, temperature=0.7),
            )
            return response.text
        except Exception as e:
            last_error = e
    raise last_error

CITIES = [
    "Taxila / Wah Cantt",
    "Rawalpindi / Islamabad",
    "Haripur",
    "KTS (Khalabat Township)",
    "Abbottabad",
    "Mansehra",
    "Swat",
    "Attock",
    "Kamra",
    "Hazro",
    "Swabi",
    "Charsadda",
    "Peshawar",
    "Lahore",
    "Karachi",
    "Faisalabad",
    "Multan",
    "Quetta"
]

with st.container(border=True):
    st.markdown("#### 🎯 Set Your Weekly Targets")
    with st.form("budget_form", border=False):
        col1, col2 = st.columns(2)
        with col1:
            city = st.selectbox("📍 City / Town", CITIES)
        with col2:
            budget = st.number_input("💰 Weekly Budget (PKR)", min_value=1000, max_value=200000, value=7000, step=500)
        col3, col4 = st.columns(2)
        with col3:
            members = st.slider("👨‍👩‍👧‍👦 Household Size", min_value=1, max_value=15, value=4)
        with col4:
            diet_style = st.selectbox("🍽️ Culinary Vibe", ["Balanced Desi (Chicken 2x/week)", "Smart Saver (Daal, Sabzi & Eggs)", "High-Protein Fitness", "Kid-Friendly Mild Spices"])
        extra_notes = st.text_input("📝 Custom Preferences (Optional)", placeholder="e.g., No beef, include chai/sugar in Rashan")
        submitted = st.form_submit_button("⚡ Generate My Nivala Plan", use_container_width=True)

if submitted:
    with st.spinner(f"Scanning {city} market rates & architecting your 7-day plan..."):
        user_prompt = f"City: {city} | Weekly Budget: PKR {budget} | Family Size: {members} people | Meal Style: {diet_style} | Extra Notes: {extra_notes or 'None'}"
        try:
            st.session_state["current_plan"] = call_gemini(user_prompt)
            st.session_state["city"] = city
            st.session_state["budget"] = budget
            st.session_state["members"] = members
        except Exception as e:
            st.error(f"Server briefly busy. Tap Generate again: {e}")

if "current_plan" in st.session_state:
    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("📍 Market", st.session_state["city"].split("/")[0].split("(")[0].strip())
    m2.metric("💰 Budget Cap", f"PKR {st.session_state['budget']:,}")
    m3.metric("👥 Family", f"{st.session_state['members']} Members")
    with st.container(border=True):
        st.markdown(st.session_state["current_plan"])
    st.download_button("📥 Download Bazaar List & Meal Plan (.txt)", data=st.session_state["current_plan"], file_name="nivala_ai_plan.txt", mime="text/plain", use_container_width=True)
    with st.container(border=True):
        st.markdown("#### 🔄 Live Agent Studio")
        followup = st.text_input("Command:", placeholder="e.g., Translate the Rashan list into Urdu, or swap Tuesday dinner for Biryani", label_visibility="collapsed")
        if st.button("✨ Refine Plan Instantly", use_container_width=True) and followup:
            with st.spinner("Updating your plan..."):
                refine_prompt = f"Current plan:\n{st.session_state['current_plan']}\n\nUser request: {followup}\nKeep strictly under PKR {st.session_state['budget']} for {st.session_state['city']}."
                try:
                    st.session_state["current_plan"] = call_gemini(refine_prompt)
                    st.rerun()
                except Exception as e:
                    st.error(f"Could not update right now: {e}")
