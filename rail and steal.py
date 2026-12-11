import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="RailGuard",
    page_icon="🚆",
    layout="wide"
)

st.title("🚆 RailGuard")
st.subheader("Predictive Railway Maintenance System")
st.caption("Demonstration prototype using sample equipment data")

# Sample equipment data
data = {
    "Equipment": [
        "Point Machine 01",
        "Track Motor 02",
        "Bearing 03",
        "Signal Unit 04",
        "Rail Motor 05"
    ],
    "Temperature": [45, 78, 68, 38, 85],
    "Vibration": [2.1, 7.8, 5.5, 1.5, 9.2],
    "Hours Used": [120, 850, 600, 100, 950]
}

df = pd.DataFrame(data)

# Calculate demonstration risk
def calculate_risk(row):
    if row["Temperature"] >= 80 or row["Vibration"] >= 8:
        return "High"
    elif row["Temperature"] >= 65 or row["Vibration"] >= 5:
        return "Medium"
    return "Low"

df["Risk"] = df.apply(calculate_risk, axis=1)

# Dashboard metrics
high = (df["Risk"] == "High").sum()
medium = (df["Risk"] == "Medium").sum()
healthy = (df["Risk"] == "Low").sum()

st.divider()
c1, c2, c3, c4 = st.columns(4)

c1.metric("Equipment Monitored", len(df))
c2.metric("Healthy", healthy)
c3.metric("Warning", medium)
c4.metric("High Risk", high)

st.divider()

# Equipment table
st.header("📋 Equipment Health Monitoring")

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

# Select equipment
st.header("🔍 Equipment Details")

selected = st.selectbox(
    "Select equipment",
    df["Equipment"]
)

item = df[df["Equipment"] == selected].iloc[0]

a, b, c = st.columns(3)
a.metric("Temperature", f'{item["Temperature"]} °C')
b.metric("Vibration", f'{item["Vibration"]} mm/s')
c.metric("Failure Risk", item["Risk"])

# Graphs
st.header("📊 Equipment Analysis")

left, right = st.columns(2)

with left:
    fig1 = px.bar(
        df,
        x="Equipment",
        y="Temperature",
        color="Risk",
        title="Equipment Temperature"
    )
    st.plotly_chart(fig1, width="stretch")

with right:
    fig2 = px.bar(
        df,
        x="Equipment",
        y="Vibration",
        color="Risk",
        title="Equipment Vibration"
    )
    st.plotly_chart(fig2, width="stretch")

# Maintenance recommendations
st.header("🛠️ Predictive Maintenance Recommendations")

for _, row in df.iterrows():
    if row["Risk"] == "High":
        st.error(
            f'{row["Equipment"]}: High risk. '
            "Prioritize inspection and maintenance."
        )
    elif row["Risk"] == "Medium":
        st.warning(
            f'{row["Equipment"]}: Warning. '
            "Schedule preventive inspection."
        )
    else:
        st.success(
            f'{row["Equipment"]}: Healthy. '
            "Continue routine monitoring."
        )

st.divider()

st.info(
    "Note: This prototype uses predefined sample data "
    "and rule-based risk calculations. It is not connected "
    "to real railway sensors."
)

st.caption("RailGuard | Predictive Maintenance Prototype")