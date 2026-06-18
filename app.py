import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Carbon Footprint Awareness Platform", page_icon="🌍")

st.title("🌍 Carbon Footprint Awareness Platform")
st.write("Calculate your carbon footprint and get eco-friendly recommendations.")

st.header("🚗 Transportation")

vehicle = st.selectbox(
    "Select Transportation Mode",
    ["Car", "Bike", "Bus", "Train"]
)

distance = st.number_input(
    "Distance Travelled (km)",
    min_value=0.0,
    value=10.0
)

st.header("⚡ Electricity Usage")

electricity = st.number_input(
    "Monthly Electricity Usage (kWh)",
    min_value=0.0,
    value=100.0
)

if st.button("Calculate Carbon Footprint"):

    factors = {
        "Car": 0.21,
        "Bike": 0.08,
        "Bus": 0.10,
        "Train": 0.05
    }

    transport_emission = distance * factors[vehicle]
    electricity_emission = electricity * 0.82

    total_emission = transport_emission + electricity_emission

    st.success(f"🌱 Your Estimated Carbon Footprint: {total_emission:.2f} kg CO₂")

    data = pd.DataFrame({
        "Source": ["Transport", "Electricity"],
        "Emission": [transport_emission, electricity_emission]
    })

    fig, ax = plt.subplots()
    ax.bar(data["Source"], data["Emission"])
    ax.set_ylabel("CO₂ Emission (kg)")
    ax.set_title("Carbon Footprint Breakdown")

    st.pyplot(fig)

    st.subheader("💡 Suggestions")

    if total_emission > 100:
        st.warning("""
        - Use public transport more often
        - Reduce electricity consumption
        - Switch to LED lighting
        - Use renewable energy sources
        """)
    else:
        st.success("""
        Great job!
        - Continue sustainable practices
        - Encourage others to reduce emissions
        - Use energy-efficient appliances
        """)

st.markdown("---")
st.caption("Built by Shubham Raju Nagpure 🚀")