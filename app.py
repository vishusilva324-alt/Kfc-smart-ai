import streamlit as st

st.set_page_config(page_title="KFC Smart AI", page_icon="🍗", layout="centered")

# Cart eka hadanna
if "cart" not in st.session_state:
    st.session_state.cart = {}

st.markdown("""
<div style="background: linear-gradient(90deg, #E4002B, #FF6B00); padding: 25px; border-radius: 20px; text-align: center; box-shadow: 0px 4px 15px rgba(0,0,0,0.3);">
    <h1 style="color: white; font-size: 42px; margin: 0px;">🍗 KFC SMART AI</h1>
    <p style="color: #FFE600; font-size: 20px; font-weight: bold; margin: 5px;">⭐ KFC DUBAI | ORDER IN 30 SECONDS! 🛵💨</p>
    <p style="color: white; font-size: 14px; margin: 0px;">AI Food Assistant • Hot & Crispy • Fresh & Fast</p>
</div>
""", unsafe_allow_html=True)

menu = [
    {"name": "Zinger Burger", "price": 19, "desc": "Crispy Spicy Chicken + Mayo", "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=80"},
    {"name": "Spicy Wings (4 pc)", "price": 18, "desc": "Hot & Crispy Wings", "img": "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=800&q=80"},
    {"name": "Twister Wrap", "price": 16, "desc": "Soft Wrap + Chicken Strips", "img": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=800&q=80"},
    {"name": "Family Bucket (9 pc)", "price": 79, "desc": "Best for Family Dinner", "img": "https://images.ctfassets.net/a2mgcrjjefyo/1PMTIKGxHNev0EIhfyVHCm/ec1d9267cc7f3031d80a81d4a8c44792/FamilyBucket_8piece_1lgpopcorn_1lgfries_1lgside_2dips_10319_thumbnail_1600x1600px.png"},
    {"name": "Pepsi Cold Drink", "price": 6, "desc": "Ice Cold Pepsi", "img": "https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=800&q=80"},
    {"name": "Crispy Fries", "price": 9, "desc": "Golden Crispy Fries", "img": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=80"},
]

st.header("🍔 Our Menu - Tap to Add!")

for item in menu:
    with st.container(border=True):
        st.image(item["img"], use_container_width=True)
        st.subheader(item["name"])
        st.write(item["desc"])
        st.markdown(f"### 💰 {item['price']} AED")
        if st.button(f"➕ Add {item['name']} to Cart", key=f"add_{item['name']}"):
            if item["name"] in st.session_state.cart:
                st.session_state.cart[item["name"]]["qty"] += 1
            else:
                st.session_state.cart[item["name"]] = {"price": item["price"], "qty": 1}
            st.success(f"{item['name']} added! ✅")
            st.rerun()

# --- CART + TOTAL BILL ---
st.divider()
st.header("🛒 Your Cart - My Order")

if len(st.session_state.cart) == 0:
    st.info("Cart eka empty!👆")
else:
    total = 0
    for name, data in st.session_state.cart.items():
        subtotal = data["price"] * data["qty"]
        total += subtotal
        col1, col2, col3 = st.columns([3,1,1])
        with col1:
            st.write(f"**{name}** x {data['qty']}")
        with col2:
            st.write(f"{subtotal} AED")
        with col3:
            if st.button("❌", key=f"del_{name}"):
                del st.session_state.cart[name]
                st.rerun()
    
    delivery = 5
    grand_total = total + delivery
    
    st.markdown("---")
    st.write(f"Food Total: {total} AED")
    st.write(f"Delivery Fee: {delivery} AED")
    st.markdown(f"## 🧾 Grand Total: {grand_total} AED")
    
    name_input = st.text_input("Your Name:")
    if st.button("✅ Place Order "):
        if name_input == "":
            st.warning("Please type your name first!")
        else:
            st.balloons()
            st.success(f"Thank you {name_input}! 🎉 Your order is confirmed! Delivery in 30 mins! 🛵")
            st.session_state.cart = {}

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
