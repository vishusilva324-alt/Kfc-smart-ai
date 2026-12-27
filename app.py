import streamlit as st
import pandas as pd

st.set_page_config(page_title="KFC Smart AI", page_icon="🍗")
st.title("🍗 KFC Smart AI - AI Food Assistant")
st.write("KFC Dubai | Order in 30 seconds")

menu = [
    {"Item": "Zinger Burger", "Price": 19, "Type": "Spicy"},
    {"Item": "Spicy Wings (4 pc)", "Price": 18, "Type": "Spicy"},
    {"Item": "Strips (3 pc)", "Price": 16, "Type": "Mild"},
    {"Item": "Family Bucket (9 pc)", "Price": 79, "Type": "Family"},
    {"Item": "Twister", "Price": 15, "Type": "Budget"},
    {"Item": "Pepsi Cold Drink", "Price": 6, "Type": "Drink"},
]
st.subheader("📋 KFC Menu")
st.table(pd.DataFrame(menu))

st.subheader("🤖 AI Chatbot")
user_input = st.text_input("Ex: I want something spicy under 20 AED")
if user_input:
    text = user_input.lower()
    if "spicy" in text or "badagini" in text:
        st.success("AI Suggests: Zinger Burger - 19 AED OR Spicy Wings - 18 AED")
    elif "family" in text or "bucket" in text:
        st.success("AI Suggests: Family Bucket - 79 AED. Best for family!")
    elif "budget" in text or "20" in text or "cheap" in text:
        st.success("AI Suggests: Twister - 15 AED OR Strips - 16 AED")
    else:
        st.success("AI Suggests: Most Popular: Zinger Burger - 19 AED")

st.subheader("🎯 Smart Recommendation")
mood = st.selectbox("What do you like?", ["Spicy", "Family Meal", "Budget", "Hot Weather"])
if mood == "Spicy":
    st.info("Recommended: Zinger + Spicy Wings")
elif mood == "Family Meal":
    st.info("Recommended: Family Bucket 9 pc - 79 AED")
elif mood == "Budget":
    st.info("Recommended: Twister - 15 AED")
else:
    st.info("Recommended: Pepsi Cold Drink + Strips")

st.subheader("📊 Kitchen Prediction")
day = st.selectbox("Select Day", ["Friday", "Saturday", "Sunday", "Weekday"])
if day == "Friday":
    st.warning("Prediction: Friday 7pm-9pm, Zinger sales HIGH. Prepare 40% more chicken!")
elif day == "Saturday":
    st.warning("Prediction: Saturday lunch, Family Bucket sales HIGH!")
else:
    st.warning("Prediction: Normal sales. Prepare standard quantity to avoid waste.")
st.success("✅ Order Ready in 30 Seconds!")
