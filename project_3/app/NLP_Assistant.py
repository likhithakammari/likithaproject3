import streamlit as st

# Dictionary of keyword-based templates
TEMPLATES = {
    "bill": "Your energy bill may be high due to usage during peak hours or a faulty appliance like an AC. Review your hourly usage trends.",
    "fridge": "Keep your refrigerator at 3°C–5°C, don't overfill it, and avoid putting hot food inside directly.",
    "tip": "Today's tip: Unplug idle electronics and chargers — standby power adds up!",
    "fan": "An air conditioner consumes 5–10 times more power than a ceiling fan. Use fans when possible.",
    "forecast": "Based on average trends, your usage tomorrow may be around 7.5–8.5 kWh. Avoid running devices at peak hours.",
    "solar": "If your rooftop gets 6+ hours of sunlight daily, solar panels can reduce your bill by 40–60%.",
    "smart plug": "Smart plugs help track and control power usage. They are great for turning off idle devices remotely.",
    "star rating": "Always prefer 5-star appliances. They can save 30–50% energy compared to 2-star ones.",
    "peak hours": "Avoid using heavy appliances from 6 PM – 10 PM. Try early mornings or late nights.",
    "spike": "A sudden spike may be due to a new appliance or one left running. Check devices like heaters, ACs, or geysers."
}

def find_response(query):
    """Match query with keywords and return a template"""
    query = query.lower()
    for keyword, response in TEMPLATES.items():
        if keyword in query:
            return response
    return "I'm not sure about that, but try reducing heavy usage during peak hours and check your appliance efficiency."

def main():
    st.title("🤖 Ask the Energy Assistant (Offline)")
    st.write("Type any question about your home energy usage. I'll try to help!")

    query = st.text_input("💬 Your question:")

    if query:
        response = find_response(query)
        st.info(f"🗨️ You asked: {query}")
        st.success(f"💡 Assistant says:\n\n{response}")
