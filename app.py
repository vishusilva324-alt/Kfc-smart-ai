import streamlit as st

st.set_page_config(page_title="KFC Smart AI", page_icon="🍗", layout="wide")

st.markdown("<h1 style='text-align:center; color:#E4002B;'>🍗 KFC SMART AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>KFC Dubai | Order in 30 Seconds!</p>", unsafe_allow_html=True)

st.header("🍔 Our Menu")

menu = [
    {"emoji": "🍔", "name": "Zinger Burger", "price": 19, "type": "Spicy 🌶️", "desc": "Crispy spicy chicken + mayo"},
    {"emoji": "🍗", "name": "Spicy Wings (4 pc)", "price": 18, "type": "Spicy 🌶️", "desc": "Hot & crispy wings"},
    {"emoji": "🌯", "name": "Twister Wrap", "price": 16, "type": "Mild 😋", "desc": "Soft wrap with chicken strips"},
    {"emoji": "🪣", "name": "Family Bucket (9 pc)", "price": 79, "type": "Family 👨‍👩‍👧", "desc": "Best for family dinner"},
    {"emoji": "🥤", "name": "Pepsi Cold Drink", "price": 6, "type": "Drink 🧊", "desc": "Ice cold Pepsi"},
    {"emoji": "🍟", "name": "Crispy Fries", "price": 9, "type": "Side 😍", "desc": "Golden crispy fries"},
]

cols = st.columns(3)
for i, item in enumerate(menu):
    with cols[i % 3]:
        st.markdown(f"""
        <div style="background-color:#FFF5F5; padding:15px; border-radius:15px; text-align:center; border:2px solid #FFE0E0;">
            <div style="font-size:50px;">{item['emoji']}</div>
            <h3>{item['name']}</h3>
            <p>{item['desc']}</p>
            <p><b>💰 {item['price']} AED</b> | {item['type']}</p>
        </div>
        <br>
        """, unsafe_allow_html=True)

st.divider()
st.header("🤖 AI Chatbot")
user_input = st.text_input("Ex: I want something spicy under 20 AED")
if user_input:
    text = user_input.lower()
    if "spicy" in text:
        st.success("Recommended: Zinger Burger + Spicy Wings! 🌶️")
    elif "cheap" in text or "under" in text or "budget" in text:
        st.success("Recommended: Twister + Pepsi - Budget Friendly! 💰")
    elif "family" in text:
        st.success("Recommended: Family Bucket - Best for Family! 👨‍👩‍👧‍👦")
    else:
        st.success("Recommended: Zinger Burger - Most Popular! 🔥")

st.divider()
st.header("🎯 Smart Recommendation")
choice = st.selectbox("What do you like?", ["Spicy", "Mild", "Budget", "Family"])
if choice == "Spicy":
    st.info("Recommended: Zinger + Spicy Wings")
elif choice == "Mild":
    st.info("Recommended: Twister Wrap")
elif choice == "Budget":
    st.info("Recommended: Twister + Pepsi")
else:
    st.info("Recommended: Family Bucket (9 pc)")

st.divider()
st.header("👨‍🍳 Kitchen Prediction")
day = st.selectbox("Select Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
if day in ["Friday", "Saturday", "Sunday"]:
    st.warning(f"{day}: Weekend! Zinger sales HIGH. Prepare 40% more chicken!")
else:
    st.success(f"{day}: Normal day. Prepare regular stock. ✅")

st.write("---")
st.write("Made with ❤️ | KFC Smart AI")
