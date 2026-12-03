import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Nivala AI — Smart Rashan & Meal Studio",
    page_icon="✨",
    layout="centered"
)

# Luxury Dark-Obsidian + Emerald & Gold Startup UI
st.markdown("""
<style>
@import url('https://googleapis.com');

/* App-wide Dark Luxury Theme */
.stApp {
    background: radial-gradient(circle at top right, #063729 0%, #090d16 42%, #05070c 100%);
    color: #f8fafc;
    font-family: 'Plus Jakarta Sans', sans-serif;
}

#MainMenu, footer, header {visibility: hidden;}

/* Top Brand Bar */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.65rem 1.1rem;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 14px;
    margin-bottom: 1.1rem;
    backdrop-filter: blur(12px);
}
.nav-logo {
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
    font-size: 1.15rem;
    letter-spacing: -0.02em;
    color: #ffffff;
}
.nav-logo span {
    color: #10b981;
}
.nav-status {
    font-size: 0.75rem;
    font-weight: 700;
    color: #34d399;
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(16, 185, 129, 0.35);
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
}

/* Energetic Hero Card */
.hero-card {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.16) 0%, rgba(245, 158, 11, 0.10) 50%, rgba(15, 23, 42, 0.85) 100%);
    border: 1px solid rgba(52, 211, 153, 0.32);
    border-radius: 24px;
    padding: 2.1rem 1.7rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.15);
    position: relative;
    overflow: hidden;
}
.hero-kicker {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #fbbf24;
    background: rgba(245, 158, 11, 0.15);
    border: 1px solid rgba(251, 191, 36, 0.35);
    padding: 0.28rem 0.8rem;
    border-radius: 999px;
    margin-bottom: 0.85rem;
}
.hero-heading {
    font-family: 'Outfit', sans-serif;
    font-size: 2.45rem;
    font-weight: 800;
    line-height: 1.1;
    margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #a7f3d0 55%, #fde68a 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-desc {
    color: #cbd5e1;
    font-size: 0.98rem;
    line-height: 1.55;
    margin-top: 0.7rem;
    margin-bottom: 1.2rem;
}

/* Feature Badges */
.chip-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.chip {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #e2e8f0;
    padding: 0.34rem 0.8rem;
    border-radius: 10px;
    font-size: 0.78rem;
    font-weight: 600;
}

/* Glass Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.68) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-radius: 20px !important;
    backdrop-filter: blur(14px) !important;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35) !important;
}

/* Vibrant Gradient CTA Button */
div.stButton > button, div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #10b981 0%, #059669 50%, #d97706 100%) !important;
    background-size: 200% auto !important;
    color: #ffffff !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    letter-spacing: 0.02em !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.75rem 1.4rem !important;
    box-shadow: 0 8px 25px rgba(16, 185, 129, 0.35) !important;
    transition: all 0.3s ease !important;
}
div.stButton > button:hover, div.stFormSubmitButton > button:hover {
    background-position: right center !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 30px rgba(245, 158, 11, 0.4) !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background: rgba(16, 185, 129, 0.08);
    border: 1px solid rgba(16, 185, 129, 0.25);
    padding: 0.8rem 1rem;
    border-radius: 14px;
}
</style>

<div class="navbar">
    <div class="nav-logo">NIVALA<span>.AI</span></div>
    <div class="nav-status">● LIVE PKR ENGINE</div>
</div>

<div class="hero-card">
    <div class="hero-kicker">⚡ Smart Household Intelligence</div>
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
2. Provide an itemized grocery ('Rashan') table with realistic current market prices in PKR for their specific city.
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
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.7,
                ),
            )
            return response.text
        except Exception as e:
            last_error = e
    raise last_error

with st.container(border=True):
    st.markdown("#### 🎯 Set Your Weekly Targets")
    with st.form("budget_form", border=False):
        col1, col2 = st.columns(2)
        with col1:
            city = st.selectbox(
                "📍 City / Region",
                ["Rawalpindi / Islamabad / Taxila", "Lahore", "Karachi", "Peshawar", "Faisalabad", "Multan", "Quetta"]
            )
        with col2:
            budget = st.number_input("💰 Weekly Budget (PKR)", min_value=1000, max_value=200000, value=7000, step=500)

        col3, col4 = st.columns(2)
        with col3:
            members = st.slider("👨‍👩‍👧‍👦 Household Size", min_value=1, max_value=15, value=4)
        with col4:
            diet_style = st.selectbox(
                "🍽️ Culinary Vibe",
                ["Balanced Desi (Chicken 2x/week)", "Smart Saver (Daal, Sabzi & Eggs)", "High-Protein Fitness", "Kid-Friendly Mild Spices"]
            )

        extra_notes = st.text_input(
            "📝 Custom Preferences (Optional)",
            placeholder="e.g., No beef, include chai/sugar in Rashan, diabetic-friendly"
        )
        submitted = st.form_submit_button("⚡ Generate My Nivala Plan", use_container_width=True)

if submitted:
    with st.spinner(f"Scanning {city} market rates & architecting your 7-day plan..."):
        user_prompt = (
            f"City: {city} | Weekly Budget: PKR {budget} | "
            f"Family Size: {members} people | Meal Style: {diet_style} | Extra Notes: {extra_notes or 'None'}"
        )
        try:
            plan_text = call_gemini(user_prompt)
            st.session_state["current_plan"] = plan_text
            st.session_state["city"] = city
            st.session_state["budget"] = budget
            st.session_state["members"] = members
        except Exception as e:
            st.error(f"Server is briefly busy. Please tap Generate My Nivala Plan again: {e}")

if "current_plan" in st.session_state:
    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("📍 Market", st.session_state["city"].split("/")[0].strip())
    m2.metric("💰 Budget Cap", f"PKR {st.session_state['budget']:,}")
    m3.metric("👥 Family", f"{st.session_state['members']} Members")

    with st.container(border=True):
        st.markdown(st.session_state["current_plan"])

    st.download_button(
        label="📥 Download Bazaar List & Meal Plan (.txt)",
        data=st.session_state["current_plan"],
        file_name="nivala_ai_plan.txt",
        mime="text/plain",
        use_container_width=True,
    )

    with st.container(border=True):
        st.markdown("#### 🔄 Live Agent Studio")
        st.caption("Command Nivala AI to swap meals, cut costs further, or translate your Rashan list into Urdu.")
        followup = st.text_input(
            "Command:",
            placeholder="e.g., Translate the Rashan list into Urdu, or swap Tuesday dinner for Biryani",
            label_visibility="collapsed"
        )
        if st.button("✨ Refine Plan Instantly", use_container_width=True) and followup:
            with st.spinner("Updating your plan..."):
                refine_prompt = (
                    f"Here is the user's current plan:\n{st.session_state['current_plan']}\n\n"
                    f"User's request: {followup}\n"
    with st.container(border=True):
        st.markdown("#### 🔄 Live Agent Studio")
        st.caption("Command Nivala AI to swap meals, cut costs further, or translate your Rashan list into Urdu.")
        followup = st.text_input(
            "Command:",
            placeholder="e.g., Translate the Rashan list into Urdu, or swap Tuesday dinner for Biryani",
            label_visibility="collapsed"
        )
        if st.button("✨ Refine Plan Instantly", use_container_width=True) and followup:
            with st.spinner("Updating your plan..."):
                refine_prompt = (
                                        f"Here is the user's current plan:\n{st.session_state['current_plan']}\n\n"
                    f"User's request: {followup}\n"
                    f"Keep the budget strictly under PKR {st.session_state['budget']} for {st.session_state['city']}."
                )
                try:
                    updated_text = call_gemini(refine_prompt)
                    st.session_state["current_plan"] = updated_text
                    st.rerun()
                except Exception as e:
                    st.error(f"Could not update right now: {e}")

                    f"Here is the user's current plan:\n{st.session_state['current_plan']}\n\n"
                    f"User's request: {followup}\n"
                    f"Keep the budget strictly under PKR {st.session_state['budget']} for {st.session_state['city']}."
                )
                try:
                    updated_text = call_gemini(refine_prompt)
                    st.session_state["current_plan"] = updated_text
                    st.rerun()
                except Exception as e:
                    st.error(f"Could not update right now: {e}")
