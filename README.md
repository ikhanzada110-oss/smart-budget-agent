# 🛒 Smart Rashan & Meal Budget Agent

An AI-powered household nutrition and grocery budgeting agent built for the **DevFest Pakistan 2026 #AgentsOfChange Buildathon** (GDG Live Pakistan).

🔗 **Live App:** [https://NivalaAIstreamlit.app](https://NivalaAIstreamlit.app)

---

## 🎯 Problem Statement
Rising food inflation in Pakistan makes it challenging for households to plan balanced, nutritious weekly meals while staying within a strict weekly grocery (*Rashan*) budget.

## 💡 Solution
**Smart Rashan & Meal Budget Agent** acts as a localized AI household planner that generates:
* **City-Aware PKR Budgeting:** Tailors itemized grocery lists and estimated market prices for major Pakistani cities (Rawalpindi/Islamabad/Taxila, Lahore, Karachi, Peshawar, Faisalabad, Multan, Quetta).
* **7-Day Desi Meal Plan:** Balanced Breakfast, Lunch, and Dinner schedules customized to family size and dietary preferences.
* **Interactive Refinement & Urdu Support:** Users can ask the agent to swap dishes, reduce costs further, or translate the grocery list into Urdu in real time.
* **One-Tap Download:** Export the complete plan and shopping list directly to a mobile device.

---

## 🛠️ Tech Stack
* **AI Model:** Google Gemini API (`gemini-3.5-flash-lite` with automatic `gemini-3.5-flash` fallback) via `google-genai` SDK
* **Frontend & Hosting:** Streamlit & Streamlit Community Cloud
* **Language:** Python

---

## 🚀 Run Locally
```bash
git clone https://github.com
cd smart-budget-agent
pip install -r requirements.txt
# Add GEMINI_API_KEY="your_key" to .streamlit/secrets.toml
streamlit run app.py
```
