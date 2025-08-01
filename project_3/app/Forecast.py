import streamlit as st
from src.forecasting import forecast_energy

def main():
    st.title("📅 Forecast (Simulated)")

    forecast = forecast_energy()
    st.dataframe(forecast)
