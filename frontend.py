import streamlit as st
import requests
import pandas as pd
import numpy as np
from datetime import datetime


st.set_page_config(page_title="Versa AI", layout="wide", page_icon="🧩")


st.markdown("""
    <style>
    .block-container {padding-top: 2rem;}
    div[data-testid="stMetric"] {
        background-color: #1E1E1E !important;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #333;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    div[data-testid="stMetricLabel"] > div { color: #B0B0B0 !important; }
    div[data-testid="stMetricValue"] > div { color: #FFFFFF !important; }
    </style>
    """, unsafe_allow_html=True)



def render_swe_dashboard():
    """Renders the GitHub & LeetCode View"""
    st.subheader("🔥 GitHub Trending & Activity")
    col1, col2 = st.columns([2, 1])

    with col1:
        data = pd.DataFrame({
            "Repository": ["versa-ai/backend", "microsoft/fastapi", "google/jax", "meta/llama3"],
            "Stars": [124, 45000, 23000, 15000],
            "Language": ["Python", "Python", "Python", "C++"],
            "Growth": ["+12%", "+5%", "+8%", "+25%"]
        })
        st.dataframe(data, use_container_width=True, hide_index=True)

    with col2:
        st.info("🧩 **Daily LeetCode Challenge**")
        st.markdown("### Median of Two Sorted Arrays")
        st.caption("Difficulty: Hard | Solved: 45%")
        st.code("def findMedianSortedArrays(nums1, nums2):", language="python")
        if st.button("Solve with Versa AI"):
            st.toast("Asking AI for hints...")


def render_business_dashboard():

    st.subheader("📈 Global Market Watch")
    c1, c2, c3 = st.columns(3)
    c1.metric("NASDAQ", "16,240.50", "+1.2%")
    c2.metric("S&P 500", "5,120.10", "+0.8%")
    c3.metric("BTC-USD", "$69,420.00", "-2.1%")

    st.markdown("### Portfolio Performance")
    chart_data = pd.DataFrame(
        np.random.randn(50, 3),
        columns=["Tech", "Health", "Energy"]
    )
    st.line_chart(chart_data)


def render_doctor_dashboard():
    """Renders the Medical Schedule & News"""
    st.subheader("🩺 Cardiologist Workspace")
    col1, col2 = st.columns(2)

    with col1:
        st.success("📅 **Patient Appointments (Today)**")
        schedule = pd.DataFrame({
            "Time": ["09:00 AM", "10:30 AM", "02:00 PM"],
            "Patient": ["John Doe", "Sarah Connor", "Bruce Wayne"],
            "Reason": ["Routine Checkup", "Arrhythmia Follow-up", "Chest Pain"]
        })
        st.table(schedule)

    with col2:
        st.warning("💊 **Drug Interaction Alerts**")
        st.write("• **Warfarin & Aspirin:** High risk of bleeding.")
        st.write("• **Lisinopril & Potassium:** Monitor K+ levels.")
        st.button("Check New Interaction")





with st.sidebar:
    st.title("🧩 Versa")
    st.markdown("Generative UI for Professionals")
    selected_role = st.text_input("Who are you today?", "SWE")
    generate_btn = st.button("Generate Interface", type="primary")


if "current_role" not in st.session_state:
    st.session_state.current_role = None
if "messages" not in st.session_state:
    st.session_state.messages = []


if generate_btn:
    with st.spinner("Consulting Neural Architect..."):
        try:

            response = requests.post(
                "http://127.0.0.1:8000/workspace",
                json={"role": selected_role}
            )

            if response.status_code == 200:
                config = response.json()
                st.session_state.current_role = config["role_detected"]
                st.session_state.config = config


                st.session_state.messages = []
                st.session_state.messages.append({
                    "role": "system",
                    "content": config["system_prompt"]
                })
            else:
                st.error("Backend Error!")

        except:
            st.error("🚨 Connection failed. Is Uvicorn running?")


if st.session_state.current_role:

    role = st.session_state.current_role.upper()
    st.markdown(f"# 👨‍💻 Workspace: {role}")
    st.divider()

    if st.session_state.current_role == "swe":
        render_swe_dashboard()
    elif st.session_state.current_role in ["businessman", "business", "entrepreneur"]:
        render_business_dashboard()
    elif st.session_state.current_role == "doctor":
        render_doctor_dashboard()
    else:
        st.info("General Assistant Mode Active")
        st.write("Time: " + str(datetime.now().strftime("%H:%M")))


    st.divider()


    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])


    if prompt := st.chat_input(f"Ask your {role} Assistant..."):

        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)


        with st.chat_message("assistant"):

            model_name = st.session_state.config.get('selected_model', 'llama3')

            with st.spinner(f"Thinking using {model_name}..."):
                try:
                    payload = {
                        "messages": st.session_state.messages,
                        "model": model_name
                    }


                    response = requests.post("http://127.0.0.1:8000/chat", json=payload)

                    if response.status_code == 200:
                        ai_content = response.json()["content"]
                        st.markdown(ai_content)
                        # Save to history
                        st.session_state.messages.append({"role": "assistant", "content": ai_content})
                    else:
                        st.error(f"Backend Error: {response.status_code}")
                        st.json(response.json())

                except Exception as e:
                    st.error(f"Connection Error: {e}")


else:
    st.info("👈 Enter a profession in the sidebar to generate your UI.")