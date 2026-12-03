import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Smart Rashan & Meal Agent", page_icon="🛒", layout="centered")

st.title("🛒 Smart Rashan & Meal Budget Agent")
st.caption("AI-powered Pakistani household meal planner & inflation-smart grocery agent")

api_key = st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("API Key missing! Please add GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are an expert Pakistani household nutritionist and smart grocery budget planner.
Given the user's city, weekly budget in PKR, number of family members, and preferences:
1. Create a practical, culturally relevant 7-day Pakistani meal plan (Breakfast, Lunch, Dinner).
2. Provide an itemized grocery ('Rashan') list with realistic current market prices in PKR for their city.
3. Ensure the total estimated cost stays strictly at or below the user's budget.
4. End with 3 actionable money-saving tips tailored to their inputs.
Format cleanly with Markdown headings, bullet points, and a summary cost table.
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

with st.form("budget_form"):
    col1, col2 = st.columns(2)
    with col1:
        city = st.selectbox(
            "City / Region",
            ["Rawalpindi / Islamabad / Taxila", "Lahore", "Karachi", "Peshawar", "Faisalabad", "Multan", "Quetta"]
        )
    with col2:
        budget = st.number_input("Weekly Budget (PKR)", min_value=1000, max_value=200000, value=7000, step=500)

    members = st.slider("Number of Family Members", min_value=1, max_value=15, value=4)
    preferences = st.text_input(
        "Preferences / Restrictions",
        value="Balanced desi meals, chicken twice a week"
    )
    submitted = st.form_submit_button("Generate My Plan 🚀", use_container_width=True)

if submitted:
    with st.spinner(f"Calculating {city} market rates and building your plan..."):
        user_prompt = (
            f"City: {city} | Weekly Budget: PKR {budget} | "
            f"Family Size: {members} people | Preferences: {preferences}"
        )
        try:
            plan_text = call_gemini(user_prompt)
            st.session_state["current_plan"] = plan_text
            st.session_state["city"] = city
            st.session_state["budget"] = budget
        except Exception as e:
            st.error(f"Temporary server busy error. Please tap Generate again: {e}")

if "current_plan" in st.session_state:
    st.success("Your personalized Rashan & Meal Plan is ready!")
    st.markdown(st.session_state["current_plan"])

    st.download_button(
        label="📥 Download Rashan & Meal Plan (.txt)",
        data=st.session_state["current_plan"],
        file_name="weekly_rashan_plan.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.divider()
    st.subheader("🔄 Refine or Translate Your Plan")
    followup = st.text_input(
        "Ask the agent to adjust dishes, cut costs further, or translate into Urdu:",
        placeholder="e.g., Translate the grocery list into Urdu, or replace chicken with daal/sabzi"
    )
    if st.button("Update Plan ✨", use_container_width=True) and followup:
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
