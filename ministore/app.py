import streamlit as st
from data import products

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# ------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.hero {
    background: linear-gradient(135deg,#2563eb,#06b6d4);
    padding: 40px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 30px;
}

.product-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    min-height: 250px;
}

.product-title {
    font-size: 24px;
    font-weight: bold;
    color: #1f2937;
}

.product-category {
    color: #2563eb;
    font-weight: bold;
}

.product-price {
    color: green;
    font-size: 24px;
    font-weight: bold;
}

.support-btn {
    position: fixed;
    bottom: 25px;
    right: 25px;
    background-color: #2563eb;
    color: white;
    padding: 15px 25px;
    border-radius: 50px;
    text-decoration: none;
    font-weight: bold;
    z-index: 9999;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

st.sidebar.title("🛍 Categories")

categories = ["All"] + sorted(
    list(set([p["category"] for p in products]))
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

st.sidebar.markdown("---")

st.sidebar.subheader("🛒 Shopping Cart")

st.sidebar.info("""
Items: 0

Total: ₹0
""")

# ------------------------------------------------
# HERO SECTION
# ------------------------------------------------

st.markdown("""
<div class="hero">
<h1>🛒 MiniStore</h1>
<h3>Your One-Stop Online Shopping Destination</h3>
<p>Discover premium products at amazing prices.</p>
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------
# WELCOME SECTION
# ------------------------------------------------

st.header("Welcome to MiniStore")

st.write("""
Browse our premium collection of electronics,
fashion accessories, furniture, and lifestyle products.
""")

st.divider()

# ------------------------------------------------
# FILTER PRODUCTS
# ------------------------------------------------

if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        p for p in products
        if p["category"] == selected_category
    ]

# ------------------------------------------------
# PRODUCTS
# ------------------------------------------------

st.subheader("🔥 Featured Products")

cols = st.columns(3)

for i, product in enumerate(filtered_products):

    with cols[i % 3]:

        st.markdown(
            f"""
            <div class="product-card">

            <div class="product-title">
            {product['name']}
            </div>

            <br>

            <div class="product-category">
            {product['category']}
            </div>

            <br>

            <div>
            {product['description']}
            </div>

            <br>

            <div class="product-price">
            ₹{product['price']:,}
            </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            f"Add to Cart",
            key=product["name"]
        )

# ------------------------------------------------
# SUPPORT BUTTON
# ------------------------------------------------

st.markdown("""
<a href="/Support_Chatbot" class="support-btn">
💬 Support
</a>
""", unsafe_allow_html=True)