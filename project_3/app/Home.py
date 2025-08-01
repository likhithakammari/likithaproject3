import streamlit as st
import pandas as pd
import plotly.express as px

def main():
    st.title(" Home Energy Dashboard (Live Data)")

    try:
        df = pd.read_csv("data/sample_energy_data.csv", sep=';', low_memory=False)

        # Combine Date and Time
        df["DateTime"] = pd.to_datetime(df["Date"] + ' ' + df["Time"], format="%d/%m/%Y %H:%M:%S")

        # Drop NA and keep recent 1 day data for performance
        df = df.dropna()
        df = df.sort_values("DateTime").tail(1440)  # last 1 day @ 1-min interval

        # Convert columns to numeric
        df["Global_active_power"] = pd.to_numeric(df["Global_active_power"], errors='coerce')

        # Line Chart: Active Power
        fig = px.line(df, x="DateTime", y="Global_active_power",
                      title="Global Active Power (kW) over Time",
                      labels={"DateTime": "Time", "Global_active_power": "Power (kW)"},
                      markers=False)
        st.plotly_chart(fig, use_container_width=True)

        # Sub-Metering Area Chart
        for sm in ["Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]:
            df[sm] = pd.to_numeric(df[sm], errors='coerce')

        st.write("###  Sub-Metering Breakdown")
        fig2 = px.area(df, x="DateTime", y=["Sub_metering_1", "Sub_metering_2", "Sub_metering_3"],
                       labels={"value": "Watt-hours", "variable": "Sub-meter"},
                       title="Energy Consumption by Sub-Meter")
        st.plotly_chart(fig2, use_container_width=True)

        st.write("###  Raw Data Snapshot")
        st.dataframe(df[["DateTime", "Global_active_power", "Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]].tail(10))

    except Exception as e:
        st.error(f"⚠️ Failed to load data: {e}")
