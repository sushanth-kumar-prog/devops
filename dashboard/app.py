import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
import sys
import os
import torch

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.storage import DataStorage
from green_ai.lstm_model import CarbonLSTM
from security.risk_engine import RiskEngine

st.set_page_config(page_title="AI-Augmented DevOps", layout="wide")

st.title("AI-Augmented DevOps Framework")
st.markdown("### Sustainable, Secure, and Transparent Software Delivery")

# Initialize components
storage = DataStorage()
risk_engine = RiskEngine()

# Sidebar for controls
st.sidebar.header("Control Panel")
auto_refresh = st.sidebar.checkbox("Auto-refresh Data", value=True)
refresh_rate = st.sidebar.slider("Refresh Rate (s)", 1, 10, 2)

# Layout: 3 Columns
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Green AI (Energy)")
    # Fetch Carbon Data
    carbon_df = storage.get_latest_data('carbon_intensity', limit=50)
    if not carbon_df.empty:
        current_ci = carbon_df.iloc[0]['carbon_intensity']
        st.metric("Current Carbon Intensity", f"{current_ci:.2f} gCO2/kWh", delta_color="inverse")
        
        fig_ci = px.line(carbon_df, x='timestamp', y='carbon_intensity', title="Carbon Intensity Trend")
        st.plotly_chart(fig_ci, use_container_width=True)
    else:
        st.info("No Carbon Data Available")

with col2:
    st.subheader("Operational Telemetry")
    telemetry_df = storage.get_latest_data('telemetry', limit=50)
    if not telemetry_df.empty:
        cpu = telemetry_df.iloc[0]['cpu_usage']
        latency = telemetry_df.iloc[0]['latency_ms']
        
        c1, c2 = st.columns(2)
        c1.metric("CPU Usage", f"{cpu:.1f}%")
        c2.metric("Latency", f"{latency:.1f}ms")
        
        fig_tel = go.Figure()
        fig_tel.add_trace(go.Scatter(x=telemetry_df['timestamp'], y=telemetry_df['cpu_usage'], name='CPU'))
        fig_tel.add_trace(go.Scatter(x=telemetry_df['timestamp'], y=telemetry_df['memory_usage'], name='Memory'))
        fig_tel.update_layout(title="System Resources")
        st.plotly_chart(fig_tel, use_container_width=True)
    else:
        st.info("No Telemetry Data Available")

with col3:
    st.subheader("Security & Risk")
    # Mock Security State for Demo
    risk_score = 0
    if not telemetry_df.empty:
        # Calculate dynamic risk
        risk_score = risk_engine.calculate_risk_score({'is_secure': True}, [], telemetry_df)
    
    st.metric("Current Risk Score", f"{risk_score}/100", delta_color="inverse")
    
    st.markdown("#### Active Alerts")
    if risk_score > 50:
        st.error("High Risk Detected! Deployment Halted.")
    elif risk_score > 20:
        st.warning("Moderate Risk. Manual Approval Required.")
    else:
        st.success("System Healthy. Auto-Deployment Active.")

    # Human-in-the-loop Override
    st.markdown("---")
    st.markdown("#### Human Oversight")
    if st.button("Override AI Decision"):
        st.warning("Override signal sent to Orchestrator.")

# Logs Section
st.markdown("### Pipeline Logs")
logs_df = storage.get_latest_data('logs', limit=10)
if not logs_df.empty:
    st.dataframe(logs_df)

if auto_refresh:
    time.sleep(refresh_rate)
    st.rerun()
