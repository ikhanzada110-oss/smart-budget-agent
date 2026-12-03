import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Nivala AI | Smart Rashan & Meal Studio",
    page_icon="🌿",
    layout="centered"
)

# Custom Startup-Grade UI Styling
st.markdown("""
<style>
@import url('https://googleapis.com');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Hide default Streamlit branding for a cleaner product look */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Hero Banner */
.hero-box {
    background: linear-gradient(135deg, #064e3b 0%, #047857 55%, #0f766e 100%);
    padding: 2rem 1.6rem;
    border-radius: 20px;
    color: #ffffff;
    margin-bottom: 1.5rem;
    box-shadow: 0 12px 30px rgba(6, 78, 59, 0.22);
    border: 1px solid rgba(255, 255, 255, 0.14);
}
.hero-badge {
    display: inline-block;
    background: rgba(251, 191, 36, 0.18);
    color: #fde68a;
    border: 1px solid rgba(251, 191, 36, 0.4);
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    margin-bottom: 0.7rem;
}
.hero-title {
    font-size: 2.1rem;
    font-weight: 800;
    margin: 0;
    letter-spacing: -0.02em;
    line-height: 1.15;
}
.hero-sub {
    font-size: 0.96rem;
    color: #d1fae5;
    margin-top: 0.55rem;
    margin-bottom: 0;
    line-height: 1.5;
}

/* Feature Pills */
.pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 1.2rem;
}
.pill {
    background: rgba(16, 185, 129, 0.12);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 0.32rem 0.75rem;
    border-radius: 10px;
    font-size: 0.8rem;
    font-weight: 600;
}

/* Primary Action Button */
div.stButton > button, div.stFormSubmitButton > button {
    background: linear-gradient(135deg, #059669 0%, #047857 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 1.2rem !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    box-shadow: 0 6px 18px rgba(5, 150, 105, 0.28) !important;
    transition: all 0.2s ease !important;
}
div.stButton > button:hover, div.stFormSubmitButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 22px rgba(5, 150, 105, 0.38) !important;
}
</style>

<div class="hero-box">
    <div class="hero-badge">🇵🇰 PAKISTAN'S SMART HOUSEHOLD AI</div>
    <h1 class="hero-title">🌿 Nivala AI</h1>
    <p class="hero-sub">Precision 7-day desi meal planning & inflation-smart Rashan budgeting tailored to your city's live market rates.</p>
</div>

<div class="pill-row">
    <span class="pill">📍 City-Aware PKR Rates</span>
    <span class="pill">🥗 Balanced Desi Nutrition</span>
    <span class="pill">🇵🇰 Instant Urdu Translation</span>
    <span class="pill">📥 Offline Bazaar Export</span>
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
    st.markdown("### ⚙️ Configure Your Household Plan")
    with st.form("budget_form", border=False):
        col1, col2 = st.columns(2)
        with col1:
            city = st.selectbox(
                "📍 Select City / Region",
                ["Rawalpindi / Islamabad / Taxila", "Lahore", "Karachi", "Peshawar", "Faisalabad", "Multan", "Quetta"]
            )
        with col2:
            budget = st.number_input("💰 Weekly Rashan Budget (PKR)", min_value=1000, max_value=200000, value=7000, step=500)

        col3, col4 = st.columns(2)
        with col3:
            members = st.slider("👨‍👩‍👧‍👦 Family Members", min_value=1, max_value=15, value=4)
        with col4:
            diet_style = st.selectbox(
                "🍽️ Meal Style",
                ["Balanced Desi (Chicken 2x/week)", "Budget Saver (Daal, Sabzi & Eggs)", "High-Protein Fitness", "Kid-Friendly Mild Spices"]
            )

        extra_notes = st.text_input(
            "📝 Custom Notes (Optional)",
            placeholder="e.g., No beef, include tea/sugar in Rashan, diabetic-friendly"
        )
        submitted = st.form_submit_button("✨ Build My Nivala Plan", use_container_width=True)

if submitted:
    with st.spinner(f"Analyzing {city} market rates & crafting your 7-day plan..."):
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
            st.error(f"Server is briefly busy. Please tap Build My Nivala Plan again: {e}")

if "current_plan" in st.session_state:
    st.markdown("---")
    m1, m2, m3 = st.columns(3)
    m1.metric("📍 Region", st.session_state["city"].split("/")[0].strip())
    m2.metric("💰 Budget Cap", f"PKR {st.session_state['budget']:,}")
    m3.metric("👨‍👩‍👧‍👦 Household", f"{st.session_state['members']} People")

    with st.container(border=True):
        st.markdown(st.session_state["current_plan"])

    st.download_button(
        label="📥 Save Rashan & Meal Plan to Phone (.txt)",
        data=st.session_state["current_plan"],
        file_name="nivala_ai_rashan_plan.txt",
        mime="text/plain",
        use_container_width=True,
    )

    with st.container(border=True):
        st.markdown("### 🔄 Interactive Agent Refinement")
        st.caption("Ask Nivala AI to swap dishes, lower the budget further, or translate your grocery list into Urdu.")
        followup = st.text_input(
            "Your command:",
            placeholder="e.g., Translate the Rashan table into Urdu, or replace Tuesday dinner with Biryani",
            label_visibility="collapsed"
        )
        if st.button("⚡ Update Plan", use_container_width=True) and followup:
            with st.spinner("Refining your plan..."):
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
