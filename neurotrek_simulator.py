import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="🧠🚚 NeuroTrek AI Simulator", page_icon="🚛", layout="centered")

st.title("🧠🚚 Welcome to NeuroTrek")
st.markdown("### _AI-Powered Transport Mode Optimization in Supply Chain Logistics_")
st.markdown("*Reduce costs. Cut emissions. Optimize smarter.*")

with st.expander("ℹ️ What is NeuroTrek?"):
    st.write("""
    NeuroTrek uses neural network logic to recommend the optimal transport mode (FTL, LTL, Multimodal) based on:
    - Shipment volume & weight
    - Distance & urgency
    - Fuel price & environmental impact
    
    Compare AI recommendations against traditional rules — and see instant savings in cost, time, and CO₂.
    """)

# SIDEBAR — USER INPUTS
st.sidebar.header("📦 Configure Your Shipment")
volume = st.sidebar.slider("Pallets", 1, 20, 8, help="Number of pallets to ship")
distance = st.sidebar.slider("Distance (km)", 50, 2000, 600, help="Origin to destination distance")
urgency = st.sidebar.selectbox("Urgency", ["Low (5+ days)", "Medium (3 days)", "High (1-2 days)"])
fuel_price = st.sidebar.slider("Fuel Price (€/L)", 1.0, 2.0, 1.3, step=0.05)

urgency_map = {"Low (5+ days)": 5, "Medium (3 days)": 3, "High (1-2 days)": 1}
urgency_days = urgency_map[urgency]

# MOCK AI ENGINE — NEUROTREK BRAIN
def neurotrek_recommend(volume, distance, urgency_days, fuel_price):
    if volume >= 12:
        return "FTL", round(100 + distance * 0.7), 2, round(distance * 0.11)
    elif distance > 800 and fuel_price > 1.4:
        rail_km = int(distance * 0.8)
        truck_km = distance - rail_km
        cost = round(rail_km * 0.5 + truck_km * 1.2)
        co2 = round(rail_km * 0.03 + truck_km * 0.11)
        return "Multimodal (Rail + Truck)", cost, 4, co2
    else:
        return "LTL", round(50 + distance * 0.6), 3, round(distance * 0.09)

# TRADITIONAL RULE ENGINE
def traditional_rule(volume, distance, urgency_days):
    if volume >= 12:
        return "FTL", round(120 + distance * 0.8), 2, round(distance * 0.12)
    elif urgency_days <= 2:
        return "FTL", round(150 + distance * 0.9), 1, round(distance * 0.13)
    else:
        return "LTL", round(80 + distance * 0.7), 4, round(distance * 0.10)

# RUN ENGINES
nt_mode, nt_cost, nt_days, nt_co2 = neurotrek_recommend(volume, distance, urgency_days, fuel_price)
tr_mode, tr_cost, tr_days, tr_co2 = traditional_rule(volume, distance, urgency_days)

# DISPLAY RESULTS SIDE-BY-SIDE
col1, col2 = st.columns(2)

with col1:
    st.subheader("🧠 NeuroTrek AI Recommendation")
    st.success(f"**Mode**: {nt_mode}")
    st.metric(label="💰 Cost (€)", value=f"€{nt_cost:,}")
    st.metric(label="⏱️ Delivery Time", value=f"{nt_days} days")
    st.metric(label="🌿 CO₂ Emissions", value=f"{nt_co2:,} kg")

with col2:
    st.subheader("🧓 Traditional Rule Method")
    st.error(f"**Mode**: {tr_mode}")
    st.metric(label="💰 Cost (€)", value=f"€{tr_cost:,}")
    st.metric(label="⏱️ Delivery Time", value=f"{tr_days} days")
    st.metric(label="🌿 CO₂ Emissions", value=f"{tr_co2:,} kg")

# CALCULATE SAVINGS
cost_saved = tr_cost - nt_cost
co2_saved = tr_co2 - nt_co2
days_diff = tr_days - nt_days

if cost_saved > 0:
    st.success(f"🎉 **NeuroTrek Saves You**: €{cost_saved:,} | {co2_saved:,}kg CO₂ | {days_diff:+d} Days")
elif cost_saved == 0:
    st.info("🔶 NeuroTrek matches traditional cost — but may offer greener/better option.")
else:
    st.warning(f"⚠️ NeuroTrek costs €{abs(cost_saved):,} more — likely prioritizing speed or reliability.")

# SIMULATION LOG
if 'sim_log' not in st.session_state:
    st.session_state.sim_log = []

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
log_entry = {
    "Timestamp": timestamp,
    "Volume_Pallets": volume,
    "Distance_km": distance,
    "Urgency": urgency,
    "Fuel_Price_EUR_L": fuel_price,
    "NeuroTrek_Mode": nt_mode,
    "NeuroTrek_Cost_EUR": nt_cost,
    "NeuroTrek_Days": nt_days,
    "NeuroTrek_CO2_kg": nt_co2,
    "Traditional_Mode": tr_mode,
    "Traditional_Cost_EUR": tr_cost,
    "Traditional_Days": tr_days,
    "Traditional_CO2_kg": tr_co2,
    "Cost_Saved_EUR": cost_saved,
    "CO2_Saved_kg": co2_saved
}

if st.button("💾 Save This Simulation"):
    st.session_state.sim_log.append(log_entry)
    st.toast("✅ Simulation saved!", icon="💾")

# DOWNLOAD BUTTON
if st.session_state.sim_log:
    df_log = pd.DataFrame(st.session_state.sim_log)
    csv_data = df_log.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download All Simulations (CSV)",
        data=csv_data,
        file_name="neurotrek_simulations.csv",
        mime="text/csv"
    )
    with st.expander("📊 View Saved Simulations"):
        st.dataframe(df_log)

# FOOTER
st.markdown("---")
st.caption("🔬 NeuroTrek Demo v1.0 — Built with Streamlit | GDPR-Compliant | For Educational & Internal Use")
st.caption("🏆 Project by [Your Name] — Round 2 Submission")
