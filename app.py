
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IT Security Risk Tracker",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 IT Security Risk Assessment & Remediation Tracker")
st.write("Identify, assess, and track IT security risks.")

# Sample demonstration data
data = {
    "Asset": [
        "Web Server",
        "Employee Laptop",
        "Database Server",
        "Email Server",
        "Network Router"
    ],
    "Risk": [
        "Outdated Software",
        "Weak Password",
        "Unauthorized Access",
        "Phishing Exposure",
        "Misconfiguration"
    ],
    "Likelihood": [4, 3, 5, 4, 2],
    "Impact": [5, 3, 5, 4, 3],
    "Remediation Status": [
        "Open",
        "In Progress",
        "Open",
        "Resolved",
        "In Progress"
    ]
}

df = pd.DataFrame(data)

# Risk score calculation
df["Risk Score"] = df["Likelihood"] * df["Impact"]

def classify_risk(score):
    if score >= 20:
        return "Critical"
    elif score >= 12:
        return "High"
    elif score >= 6:
        return "Medium"
    return "Low"

df["Risk Level"] = df["Risk Score"].apply(classify_risk)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Risks", len(df))
col2.metric("Critical Risks", len(df[df["Risk Level"] == "Critical"]))
col3.metric(
    "Open Risks",
    len(df[df["Remediation Status"] == "Open"])
)

st.divider()

# Risk analysis
st.subheader("Risk Assessment Overview")

st.bar_chart(df["Risk Level"].value_counts())

st.subheader("Asset Risk Details")

st.dataframe(df, use_container_width=True)

st.subheader("Remediation Status")

st.bar_chart(df["Remediation Status"].value_counts())

st.caption("Demonstration project using sample risk assessment data.")
