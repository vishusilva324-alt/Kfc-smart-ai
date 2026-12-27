import streamlit as st

st.set_page_config(page_title="KFC Smart AI", page_icon="🍗", layout="wide")

st.title("🍗 KFC Smart AI - AI Food Assistant")
st.write("KFC Dubai | Order in 30 Seconds!")

st.header("🍔 KFC Menu")

# Menu with pictures
menu = [
    {"name": "Zinger Burger", "price": 19, "type": "Spicy", "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400"},
    {"name": "Spicy Wings (4 pc)", "price": 18, "type": "Spicy", "img": "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=400"},
    {"name": "Twister Wrap", "price": 16, "type": "Mild", "img": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=400"},
    {"name": "Family Bucket (9 pc)", "price": 79, "type": "Family", "img": "https://images.unsplash.com/photo-1569058242253-92a9c755a0ec?w=400"},
    {"name": "Pepsi Cold Drink", "price": 6, "type": "Drink", "img": "https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=400"},
]

cols = st.columns(3)
for i, item in enumerate(menu):
    with cols[i % 3]:
        st.image(item["img"], use_container_width=True)
        st.subheader(item["name"])
        st.write(f"💰 Price: {item['price']} AED | Type: {item['type']}")

st.divider()

st.header("🤖 AI Chatbot")
user_input = st.text_input("Ex: I want something spicy under 20 AED")
if user_input:
    text = user_input.lower()
    if "spicy" in text:
        st.success("Recommended for you: Zinger Burger + Spicy Wings! 🌶️")
    elif "cheap" in text or "under" in text or "budget" in text:
        st.success("Recommended for you: Pepsi + Twister Wrap - Budget Friendly! 💰")
    elif "family" in text:
        st.success("Recommended for you: Family Bucket (9 pc) - Best for Family! 👨‍👩‍👧‍👦")
    else:
        st.success("Recommended for you: Zinger Burger - Most Popular! 🔥")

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
    st.warning(f"{day}: Friday 7pm-9pm, Zinger sales HIGH. Prepare 40% more chicken!")
else:
    st.success(f"{day}: Normal day. Prepare regular stock. ✅")

st.write("---")
st.write("Made with ❤️ | KFC Smart AI")
