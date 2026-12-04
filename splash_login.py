import time
import streamlit as st

def render_pro_entry():
    """
    Renders a Daraz/Spotify-style animated splash screen followed by a
    sleek login gate. Returns True once the user is authenticated.
    """
    # Initialize session states
    if "splash_done" not in st.session_state:
        st.session_state.splash_done = False
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""

    # ---------------------------------------------------------
    # SCREEN 1: ANIMATED SPLASH SCREEN (Like Daraz / Spotify)
    # ---------------------------------------------------------
    if not st.session_state.splash_done:
        st.markdown("""
            <style>
            /* Hide default Streamlit chrome during splash */
            #MainMenu, header, footer {visibility: hidden;}
            .stApp {
                background: radial-gradient(circle at center, #064E3B 0%, #022C22 60%, #011611 100%);
            }
            @keyframes pulseGlow {
                0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
                70% { transform: scale(1.05); box-shadow: 0 0 0 25px rgba(16, 185, 129, 0); }
                100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
            }
            @keyframes slideUpFade {
                0% { opacity: 0; transform: translateY(25px); }
                100% { opacity: 1; transform: translateY(0); }
            }
            @keyframes fillBar {
                0% { width: 0%; }
                100% { width: 100%; }
            }
            .splash-container {
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                height: 82vh;
                text-align: center;
                color: white;
            }
            .logo-circle {
                width: 110px;
                height: 110px;
                border-radius: 50%;
                background: linear-gradient(135deg, #10B981, #059669);
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 3.2rem;
                margin-bottom: 1.5rem;
                animation: pulseGlow 1.8s infinite;
            }
            .brand-title {
                font-size: 3rem;
                font-weight: 800;
                letter-spacing: -1px;
                margin: 0;
                background: linear-gradient(90deg, #FFFFFF, #A7F3D0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                animation: slideUpFade 0.8s ease-out forwards;
            }
            .brand-tagline {
                font-size: 1.05rem;
                color: #6EE7B7;
                margin-top: 0.4rem;
                letter-spacing: 1.5px;
                text-transform: uppercase;
                animation: slideUpFade 1.1s ease-out forwards;
            }
            .loader-track {
                width: 220px;
                height: 5px;
                background: rgba(255, 255, 255, 0.15);
                border-radius: 10px;
                margin-top: 2.2rem;
                overflow: hidden;
            }
            .loader-fill {
                height: 100%;
                background: #10B981;
                border-radius: 10px;
                animation: fillBar 2.2s ease-in-out forwards;
            }
            </style>

            <div class="splash-container">
                <div class="logo-circle">🍲</div>
                <h1 class="brand-title">Nivala AI</h1>
                <p class="brand-tagline">Smart Rashan • Zero Waste • Pakistan</p>
                <div class="loader-track">
                    <div class="loader-fill"></div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        time.sleep(2.4)
        st.session_state.splash_done = True
        st.rerun()

    # ---------------------------------------------------------
    # SCREEN 2: PRO GLASSMORPHIC LOGIN GATE
    # ---------------------------------------------------------
    if not st.session_state.authenticated:
        st.markdown("""
            <style>
            .stApp {
                background: linear-gradient(135deg, #022C22 0%, #064E3B 50%, #0F172A 100%);
            }
            .login-header {
                text-align: center;
                color: #FFFFFF;
                padding-top: 2rem;
                padding-bottom: 1rem;
            }
            .login-header h2 {
                font-size: 2.2rem;
                font-weight: 800;
                margin-bottom: 0.2rem;
            }
            .login-header p {
                color: #A7F3D0;
                font-size: 1rem;
            }
            div[data-testid="stForm"] {
                background: rgba(255, 255, 255, 0.07);
                backdrop-filter: blur(14px);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 16px;
                padding: 2rem;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
            }
            div[data-testid="stForm"] label {
                color: #ECFDF5 !important;
                font-weight: 600;
            }
            </style>
        """, unsafe_allow_html=True)

        _, center_col, _ = st.columns([1, 1.3, 1])
        with center_col:
            st.markdown("""
                <div class="login-header">
                    <h2>🍲 Nivala AI</h2>
                    <p>Sign in to manage your household Rashan & weekly meal plans</p>
                </div>
            """, unsafe_allow_html=True)

            with st.form("nivala_login_form"):
                name_input = st.text_input("Household / User Name", placeholder="e.g., Hamza Family")
                phone_or_email = st.text_input("Phone Number or Email", placeholder="03XX-XXXXXXX or name@email.com")
                city_pref = st.selectbox("Default City Market", ["Rawalpindi / Islamabad / Taxila", "Lahore", "Karachi", "Peshawar", "Faisalabad"])
                
                submitted = st.form_submit_button("Continue to Nivala AI →", use_container_width=True)
                if submitted:
                    st.session_state.user_name = name_input.strip() if name_input.strip() else "Guest Household"
                    st.session_state.default_city = city_pref
                    st.session_state.authenticated = True
                    st.rerun()

            # Instant One-Click Judge / Demo Bypass
            if st.button("⚡ Instant Demo Access (Skip Login)", use_container_width=True):
                st.session_state.user_name = "DevFest Judge"
                st.session_state.default_city = "Rawalpindi / Islamabad / Taxila"
                st.session_state.authenticated = True
                st.rerun()

        return False

    return True
