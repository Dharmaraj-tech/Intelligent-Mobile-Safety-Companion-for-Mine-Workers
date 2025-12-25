import streamlit as st
import pandas as pd
import time
from edge_processor import process_data

st.set_page_config(page_title="Mine Safety Companion", layout="centered")

st.title("⛏️ Intelligent Mobile Safety Companion")
st.subheader("Real-Time Mine Worker Monitoring")

data_placeholder = st.empty()
alert_placeholder = st.empty()
sos_placeholder = st.empty()

log = []

while True:
    data = process_data()
    log.append(data)

    df = pd.DataFrame(log[-10:])

    data_placeholder.dataframe(df)

    if data["status"] == "HAZARD":
        alert_placeholder.error(data["alert"])
        sos_placeholder.warning("🚨 SOS SENT TO SUPERVISOR 🚨")
    else:
        alert_placeholder.success(data["alert"])
        sos_placeholder.empty()

    time.sleep(2)
