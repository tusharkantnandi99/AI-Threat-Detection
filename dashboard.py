import streamlit as st
import requests
import pandas as pd
import time

st.set_page_config(layout="wide")
st.title("🛡️ AI Cyber Threat Detection Dashboard")

if st.button("Download Logs"):
    requests.get("http://127.0.0.1:5000/download")
    st.success("Logs saved in backend folder")

chart = st.line_chart()
log_box = st.empty()

while True:
    try:
        res = requests.get("http://127.0.0.1:5000/data")
        data = res.json()

        if data:
            df = pd.DataFrame(data)

            df["size"] = df["data"].apply(lambda x: x[0])
            df["result"] = df["result"]

            chart.add_rows(df[["size"]])

            anomalies = df[df["result"] == -1]

            with log_box.container():
                st.subheader("🚨 Recent Anomalies")

                for _, row in anomalies.iterrows():
                    st.error(f"Anomaly Detected: {row['data']}")

    except:
        st.warning("Waiting for backend...")

    time.sleep(2)
