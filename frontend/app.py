import streamlit as st
import requests
import pandas as pd

st.title("🧠 Autonomous Data Analyst")

file = st.file_uploader("Upload CSV")

if file:
    df = pd.read_csv(file)
    st.write(df.head())

    if 'revenue' in df.columns:
        st.line_chart(df['revenue'])

    res = requests.post(
        "http://127.0.0.1:8000/analyze",
        files={"file": file}
    )

    data = res.json()

    st.write("KPIs:", data["kpis"])
    st.write("Insights:", data["insights"])