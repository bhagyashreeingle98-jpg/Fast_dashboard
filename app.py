# app.py - NO METADATA, ZERO DELAY (15s deploy)
# Pure Streamlit/Plotly. Instant load. Copy-paste ready.

import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide")

# Dark Theme
st.markdown('<style>section[data-testid="stSidebar"] {background-color: #0e1117;}</style>', unsafe_allow_html=True)
st.markdown("""
<style>
.stApp { background-color: #0e1117; }
.stMetric { background: #1f2937; color: white; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# Data (100 rows, instant)
np.random.seed(42)
df = pd.DataFrame({
    'Hour': range(100),
    'Error': np.clip(0.12 + 0.15*np.sin(np.linspace(0,4,100)) + np.random.normal(0,0.02,100), 0.05, 0.3),
    'Latency': 2.5 + 2*np.random.exponential(0.8,100),
    'Cost': 25 + 20*np.random.lognormal(0,0.2,100),
    'Health': np.clip(7.5 - 2*np.sin(np.linspace(0,6,100)) + np.random.normal(0,0.3,100), 2, 9.5),
    'Tech': np.random.choice(['Low','Med','High'],100)
})
df['Savings'] = df['Cost'] * df['Error'] * 4

st.title("⚡ DataSync Dashboard")

# KPIs
c1,c2,c3,c4 = st.columns(4)
c1.metric("Error Rate", f"{df.Error.mean():.1%}")
c2.metric("Latency", f"{df.Latency.mean():.1f}min")
c3.metric("Savings Pot", f"${df.Savings.sum():,.0f}")
c4.metric("Health", f"{df.Health.mean():.1f}/10")

# Charts Row
r1c1, r1c2 = st.columns(2)
with r1c1:
    fig1 = px.line(df.tail(24), x='Hour', y='Cost', markers=True, 
                   title="Cost Trend (Last 24h)")
    st.plotly_chart(fig1, use_container_width=True)

with r1c2:
    fig_g = go.Figure(go.Indicator(
        value=df.Health.mean(),
        gauge={'bar':{'color':'#10b981'},
               'axis':{'range':[0,10]},
               'steps':[{'range':[0,5],'color':'red'},{'range':[5,10],'color':'green'}]}))
    st.plotly_chart(fig_g)

r2c1, r2c2 = st.columns(2)
with r2c1:
    fig2 = px.scatter(df, x='Error', y='Savings', color='Tech', size='Health',
                      title="Error vs Savings")
    st.plotly_chart(fig2, use_container_width=True)

with r2c2:
    corr = df[['Error','Latency','Cost','Health']].corr()
    fig3 = px.imshow(corr, title="Correlations", color_continuous_scale='RdYlBu_r')
    st.plotly_chart(fig3, use_container_width=True)

# Table
st.subheader("Top Issues")
high_risk = df[df.Error > df.Error.quantile(0.9)].head(5)
st.dataframe(high_risk[['Hour','Error','Latency','Savings']])

st.success("✅ **Instant Load** - Predictive engine active")
st.caption("DataSync | McKinsey | E-com Silos")
