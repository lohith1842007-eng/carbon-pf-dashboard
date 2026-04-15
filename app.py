import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
import random

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Carbon & Energy Dashboard", layout="wide")

# -------- CUSTOM UI --------
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
</style>
""", unsafe_allow_html=True)

# -------- TITLE --------
st.markdown("## 🌍 Smart Energy & Carbon Monitoring System")
st.markdown("### ⚡ Improving Efficiency | 🌱 Reducing Emissions")
st.markdown("---")

# -------- INPUT --------
st.sidebar.header("⚙️ Input Parameters")

voltage = st.sidebar.slider("Voltage (V)", 200, 250, 230)
current = st.sidebar.slider("Current (A)", 1, 20, 5)
pf = st.sidebar.slider("Power Factor", 0.5, 1.0, 0.8)
hours = st.sidebar.slider("Usage Hours/Day", 1, 24, 5)

# -------- CALCULATIONS --------
power = voltage * current * pf  # W
energy_kwh = (power * hours) / 1000

apparent_power = voltage * current
loss = (1 - pf) * 100  # %

co2_emission = energy_kwh * 0.82  # kg/day
monthly_co2 = co2_emission * 30

# -------- METRICS --------
col1, col2, col3 = st.columns(3)

col1.metric("⚡ Power (kW)", f"{power/1000:.2f}")
col2.metric("🔋 Energy (kWh/day)", f"{energy_kwh:.2f}")
col3.metric("🌍 CO₂ Emission (kg/day)", f"{co2_emission:.2f}")

st.markdown("---")

# -------- POWER FACTOR STATUS --------
st.subheader("⚡ Power Factor Status")

if pf < 0.8:
    st.error("🔴 Critical Low Power Factor")
elif pf < 0.9:
    st.warning("🟡 Moderate Power Factor")
else:
    st.success("🟢 Good Power Factor")

# -------- EFFICIENCY --------
efficiency = pf * 100
st.subheader("⚙️ System Efficiency")
st.progress(int(efficiency))
st.write(f"Efficiency: **{efficiency:.2f}%**")

# -------- ENERGY LOSS --------
st.subheader("📉 Energy Loss Analysis")
st.write(f"Estimated Energy Loss: **{loss:.2f}%**")

# -------- SUGGESTION --------
if pf < 0.85:
    st.write("💡 Suggestion: Install capacitor bank to improve PF and reduce losses.")
else:
    st.write("✅ System operating efficiently")

# -------- MONTHLY CO2 --------
st.subheader("🌍 Monthly Carbon Impact")
st.write(f"Monthly CO₂ Emission: **{monthly_co2:.2f} kg**")

# -------- GRAPH: PF TREND --------
st.subheader("📊 Power Factor Trend")

time = list(range(10))
pf_values = [round(random.uniform(0.7, 1.0), 2) for _ in range(10)]

df = pd.DataFrame({"Time": time, "PF": pf_values})

fig, ax = plt.subplots()
ax.plot(df["Time"], df["PF"], marker='o')
ax.set_xlabel("Time")
ax.set_ylabel("Power Factor")
st.pyplot(fig)

# -------- GRAPH: CARBON --------
st.subheader("🌱 Carbon Emission vs Energy")

energy_range = np.linspace(1, 10, 10)
co2_values = energy_range * 0.82

fig2, ax2 = plt.subplots()
ax2.plot(energy_range, co2_values)
ax2.set_xlabel("Energy (kWh)")
ax2.set_ylabel("CO₂ (kg)")
st.pyplot(fig2)