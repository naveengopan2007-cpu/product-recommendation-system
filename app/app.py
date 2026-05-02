import streamlit as st
import pandas as pd
from model.recommender import recommend

# Page config
st.set_page_config(page_title="Laptop Store", layout="wide")

# Load data
df = pd.read_csv("data/amazon_cameras.csv")

# 🎨 HEADER
st.markdown("""
    <h1 style='text-align: center; color: #ff9900;'>🛒 Laptop Store</h1>
    <p style='text-align: center;'>Find the best laptops based on your choice</p>
""", unsafe_allow_html=True)

st.markdown("---")

# 🔍 SEARCH / SELECT
product_name = st.selectbox("🔍 Search or Select a Laptop", df['product'].unique())

st.markdown("### Selected Product")

# Show selected product details
selected = df[df['product'] == product_name].iloc[0]

col1, col2 = st.columns([1, 2])

with col1:
    st.image("https://via.placeholder.com/200", width=200)

with col2:
    st.subheader(selected['product'])
    st.write(f"💰 Price: ₹{selected['price']}")
    st.write(f"⭐ Rating: {selected['rating']}")
    st.write(f"📝 Reviews: {selected['rating_count']}")

st.markdown("---")

# 🎯 RECOMMEND BUTTON
if st.button("🧠 Show Similar Laptops"):
    results = recommend(product_name)

    st.markdown("## 🔥 Recommended for You")

    cols = st.columns(3)

    for i, item in enumerate(results):
        with cols[i % 3]:
            st.markdown("### 📦 Product")

            st.image("https://via.placeholder.com/150", width=150)

            st.write(f"**{item['product']}**")
            st.write(f"💰 ₹{item['price']}")
            st.write(f"⭐ {item['rating']}")

            st.button("View", key=i)

            st.markdown("---")