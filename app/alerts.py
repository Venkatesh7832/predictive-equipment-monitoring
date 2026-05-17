import streamlit as st

def check_alerts(air_temperature, torque):

    if air_temperature > 320:
        st.warning("⚠️ High Temperature Alert!")

    if torque > 70:
        st.error("⚠️ High Torque Detected!")