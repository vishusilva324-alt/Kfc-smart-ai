import streamlit as st

st.set_page_config(page_title="KFC Smart AI", page_icon="🍗", layout="wide")

# --- PATA + PEHEDILI AKURU ---
st.markdown("""
<style>
.stApp { background-color: #FFE8E8; }
h1 { color: #E4002B !important; text-align: center; font-size: 45px !important; font-weight: 900 !important; }
h3 { color: #000000 !important; font-size: 22px !important; font-weight: 800 !important; }
p { color: #333333 !important; font-size: 17px !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🍗 KFC SMART AI")
st.markdown("<h3 style='text-align:center; color:#000;'>KFC Dubai | Order in 30 Seconds! 🔥</h3>", unsafe_allow_html=True)

st.header("🍔 Our Menu - Lassana Photos")

menu = [
    {"name": "Zinger Burger", "price": 19, "desc": "Crispy Spicy Chicken + Mayo", "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=80"},
    {"name": "Spicy Wings (4 pc)", "price": 18, "desc": "Hot & Crispy Wings", "img": "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=800&q=80"},
    {"name": "Twister Wrap", "price": 16, "desc": "Soft Wrap + Chicken Strips", "img": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=800&q=80"},
    {"name": "Family Bucket (9 pc)", "price": 79, "desc": "Best for Family Dinner", "img": "https://images.ctfassets.net/a2mgcrjjefyo/1PMTIKGxHNev0EIhfyVHCm/ec1d9267cc7f3031d80a81d4a8c44792/FamilyBucket_8piece_1lgpopcorn_1lgfries_1lgside_2dips_10319_thumbnail_1600x1600px.png"},
    {"name": "Pepsi Cold Drink", "price": 6, "desc": "Ice Cold Pepsi", "img": "https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=800&q=80"},
    {"name": "Crispy Fries", "price": 9, "desc": "Golden Crispy Fries", "img": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=80"},
]

cols = st.columns(3)
for i, item in enumerate(menu):
    with cols[i % 3]:
        st.markdown(f"""
        <div style="background-color:white; padding:12px; border-radius:20px; text-align:center; box-shadow: 0px 4px 15px rgba(0,0,0,0.15);">
            <img src="{item['img']}" style="width:100%; height:180px; object-fit:cover; border-radius:15px;">
            <h3>{item['name']}</h3>
            <p>{item['desc']}</p>
            <p style="color:#E4002B !important; font-size:20px !important;">💰 {item['price']} AED</p>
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
