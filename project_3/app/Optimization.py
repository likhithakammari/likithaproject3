import streamlit as st
from src.optimization import get_recommendations

def main():
    st.title("⚡ Optimization Tips")
    tips = get_recommendations()
    for tip in tips:
        st.success(tip)
