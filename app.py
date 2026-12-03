import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Smart Rashan & Meal Agent", page_icon="🛒", layout="centered")

st.title("🛒 Smart Rashan & Meal Budget Agent")
st.write("Plan your weekly Pakistani meals and grocery list within your exact PKR budget.")

api_key = st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("API Key missing! Please add GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are an expert Pakistani household nutritionist and smart grocery budget planner.
Given the user's weekly budget in PKR, number of family members, and dietary preferences:
1. Create a practical, culturally relevant 7-day Pakistani meal plan (Breakfast, Lunch, Dinner).
2. Provide an itemized grocery ('Rashan') list with realistic estimated market prices in PKR.
3. Ensure the total estimated cost stays strictly at or below the user's budget.
4. End with 3 actionable money-saving tips tailored to their inputs.
Format the output cleanly with Markdown headings, bullet points, and a summary cost table.
"""

with st.form("budget_form"):
    budget = st.number_input("Weekly Grocery Budget (PKR)", min_value=1000, max_value=200000, value=7000, step=500)
    members = st.slider("Number of Family Members", min_value=1, max_value=15, value=4)
    preferences = st.text_input("Preferences / Restrictions (e.g., high protein, kids included, no beef)", value="Balanced desi meals, chicken twice a week")
    submitted = st.form_submit_button("Generate My Plan 🚀")

if submitted:
    with st.spinner("Planning your meals and calculating PKR prices..."):
        user_prompt = f"Weekly Budget: PKR {budget} | Family Size: {members} people | Preferences: {preferences}"
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
",
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.7,
                ),
            )
            st.success("Here is your personalized plan!")
            st.markdown(response.text)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
