import streamlit as st
import pandas as pd
import pydeck as pdk

st.set_page_config(page_title="Cybersecurity Log Monitor", layout="wide")

st.title("Cybersecurity Log Monitoring Dashboard")

st.write("Upload or analyze login logs to detect suspicious activity.")

uploaded_file = st.file_uploader("Upload CSV log file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("sample_logs.csv")

st.subheader("Raw Log Data")
st.dataframe(df)

st.subheader("Security Alerts")

failed_logins = df[df["event"] == "failed_login"]

ip_counts = failed_logins["ip_address"].value_counts().reset_index()
ip_counts.columns = ["ip_address", "failed_attempts"]

alerts = ip_counts[ip_counts["failed_attempts"] >= 3]

alerts = ip_counts[ip_counts["failed_attempts"] >= 3]

if not alerts.empty:

    def get_severity(attempts):
        if attempts >= 5:
            return "High"
        elif attempts >= 3:
            return "Medium"
        else:
            return "Low"

    alerts["severity"] = alerts["failed_attempts"].apply(get_severity)

if alerts.empty:
    st.success("No suspicious activity detected.")
else:
    st.error("Suspicious activity detected!")

    st.dataframe(alerts)

    csv = alerts.to_csv(index=False)

    st.download_button(
        label="Download Incident Report",
        data=csv,
        file_name="incident_report.csv",
        mime="text/csv"
    )

    for _, row in alerts.iterrows():
        st.warning(
            f"Possible brute-force attack from IP {row['ip_address']} "
            f"with {row['failed_attempts']} failed login attempts "
            f"(Severity: {row['severity']})"
        )

st.subheader("Attacker IP Location Map")

location_data = pd.DataFrame({
    "ip_address": ["192.168.1.10", "203.0.113.22"],
    "lat": [39.7392, 37.7749],
    "lon": [-104.9903, -122.4194],
    "city": ["Denver", "San Francisco"]
})

map_data = alerts.merge(location_data, on="ip_address", how="left")

map_data = map_data.dropna(subset=["lat", "lon"])

if map_data.empty:
    st.info("No attacker location data available.")
else:
    st.pydeck_chart(pdk.Deck(
        map_style=None,
        initial_view_state=pdk.ViewState(
            latitude=39.5,
            longitude=-98.35,
            zoom=3,
            pitch=40,
        ),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=map_data,
                get_position="[lon, lat]",
                get_radius="failed_attempts * 20000",
                pickable=True,
            ),
        ],
        tooltip={
            "text": "IP: {ip_address}\nCity: {city}\nFailed Attempts: {failed_attempts}\nSeverity: {severity}"
        },
    ))
    
st.subheader("Failed Login Attempts by IP")
st.bar_chart(ip_counts.set_index("ip_address"))

st.subheader("Summary")

total_logs = len(df)
total_failed = len(failed_logins)
total_success = len(df[df["event"] == "success_login"])

col1, col2, col3 = st.columns(3)

col1.metric("Total Logs", total_logs)
col2.metric("Failed Logins", total_failed)
col3.metric("Successful Logins", total_success)