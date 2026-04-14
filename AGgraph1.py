import streamlit as st
import numpy as np
import plotly.graph_objects as go

# App Configuration
st.set_page_config(layout="wide", page_title="Spaceship Physics Simulator")

st.title("🚀 Artificial Gravity & Coriolis Force Dashboard")
st.markdown(f"**Ship Radius:** 24.84m | **Astronaut Mass:** 80kg")

# --- Sidebar Controls ---
st.sidebar.header("Interactive Parameters")
pos = st.sidebar.slider("Astronaut Position (meters from center)", 0.0, 24.84, 24.84)
vel = st.sidebar.slider("Walking Velocity (m/s)", 0.0, 5.0, 1.5)
rpm_selection = st.sidebar.radio("Rotation Speed (RPM)", [6, 9, 12], index=0)

# --- Physics Constants ---
R_MAX = 24.84
MASS = 80
omega = (rpm_selection * 2 * np.pi) / 60

# --- Calculations ---
# Graph 1: Radius vs Accel
r_range = np.linspace(0, R_MAX, 100)
accel_range = (omega**2) * r_range
current_accel = (omega**2) * pos

# Graph 2: Velocity vs Coriolis
v_range = np.linspace(0, 5, 100)
coriolis_range = 2 * MASS * v_range * omega
current_coriolis = 2 * MASS * vel * omega

# --- Visualizations ---
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"Acceleration at {rpm_selection} RPM")
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=r_range, y=accel_range, name="Curve", line=dict(color='cyan')))
    fig1.add_trace(go.Scatter(x=[pos], y=[current_accel], mode='markers+text',
                             text=[f"{current_accel:.2f} m/s²"], textposition="top left",
                             marker=dict(color='white', size=12)))
    fig1.update_layout(xaxis_title="Radius (m)", yaxis_title="Acceleration (m/s²)", template="plotly_dark")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader(f"Coriolis Force at {rpm_selection} RPM")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=v_range, y=coriolis_range, name="Curve", line=dict(color='magenta')))
    fig2.add_trace(go.Scatter(x=[vel], y=[current_coriolis], mode='markers+text',
                             text=[f"{current_coriolis:.1f} N"], textposition="top left",
                             marker=dict(color='white', size=12)))
    fig2.update_layout(xaxis_title="Walking Velocity (m/s)", yaxis_title="Coriolis Force (N)", template="plotly_dark")
    st.plotly_chart(fig2, use_container_width=True)

# --- Summary Metrics ---
st.divider()
m_col1, m_col2, m_col3 = st.columns(3)
m_col1.metric("Current Gravity", f"{current_accel/9.81:.2f} G")
m_col2.metric("Effective Weight", f"{current_accel * MASS / 9.81:.1f} kg-f")
m_col3.metric("Coriolis Force", f"{current_coriolis:.1f} N")
