import streamlit as st
import pandas as pd
import plotly.express as px

# ---- Page config ----
st.set_page_config(page_title="Turbofan Maintenance Dashboard", layout="wide")

st.title("🛠️ Turbofan Predictive Maintenance Dashboard")
st.markdown("Real‑time engine failure risk monitoring based on NASA CMAPSS FD001.")

# ---- Load data ----
@st.cache_data
def load_data():
    df = pd.read_csv("data/dashboard_data.csv")
    return df

df = load_data()

# ---- Sidebar filters ----
st.sidebar.header("Filters")
all_engines = sorted(df['unit'].unique())
selected_engine = st.sidebar.selectbox("Select Engine Unit", all_engines, index=0)
threshold = st.sidebar.slider("Failure Risk Threshold", 0.0, 1.0, 0.7, 0.05)

# ---- Row 1: KPIs ----
total_engines = df['unit'].nunique()
at_risk = df[df['failure_prob'] >= threshold]['unit'].nunique()
pct_risk = at_risk / total_engines * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total Engines Monitored", total_engines)
col2.metric("Engines at Risk (≥{:.0%})".format(threshold), at_risk)
col3.metric("Fleet Health", f"{100-pct_risk:.1f}% safe")

# ---- Row 2: Selected engine detail ----
st.subheader(f"Engine {selected_engine} – Failure Probability Over Time")
engine_data = df[df['unit'] == selected_engine].sort_values('time_cycles')

fig = px.line(engine_data, x='time_cycles', y='failure_prob',
              title=f"Failure Probability – Engine {selected_engine}",
              labels={'failure_prob': 'Failure Probability', 'time_cycles': 'Cycle'})
fig.add_hline(y=threshold, line_dash="dash", line_color="red", annotation_text=f"Threshold ({threshold:.0%})")
fig.update_traces(line_color='#FF4B4B')
st.plotly_chart(fig, use_container_width=True)

# ---- Row 3: High-risk engines table ----
st.subheader("🔴 Engines Currently Above Threshold")
risky_engines = df[df['failure_prob'] >= threshold][['unit', 'time_cycles', 'failure_prob']]
risky_engines = risky_engines.sort_values('failure_prob', ascending=False)
st.dataframe(risky_engines, use_container_width=True)

# ---- Row 4: Fleet-wide risk distribution ----
st.subheader("Fleet Risk Distribution (Latest Cycle per Engine)")
latest_cycles = df.loc[df.groupby('unit')['time_cycles'].idxmax()]
fig2 = px.histogram(latest_cycles, x='failure_prob', nbins=20,
                    title="Distribution of Failure Probability Across Fleet",
                    labels={'failure_prob': 'Failure Probability'})
fig2.add_vline(x=threshold, line_dash="dash", line_color="red")
st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.caption("Built with Streamlit · NASA CMAPSS data · Model: XGBoost with SHAP")