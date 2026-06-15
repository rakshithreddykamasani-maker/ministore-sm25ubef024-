import streamlit as st

st.set_page_config(
    page_title="Support Chatbot",
    page_icon="🤖"
)

# ---------------------
# PRODUCT KNOWLEDGE
# ---------------------

product_data = {
    "iphone": "iPhone 15 costs ₹79,999 and features the A16 Bionic chip.",
    "samsung": "Samsung Galaxy S24 costs ₹69,999 with powerful AI features.",
    "nike": "Nike Air Max costs ₹8,999 and is ideal for running.",
    "sony": "Sony WH-1000XM5 costs ₹24,999 and offers noise cancellation.",
    "watch": "Smart Watch Pro costs ₹5,999 and tracks fitness activities.",
    "table": "Wooden Study Table costs ₹11,999 and is perfect for study."
}

# ---------------------
# RULE BASED CHATBOT
# ---------------------

def get_response(message):

    msg = message.lower()

    # Product Questions
    for product in product_data:
        if product in msg:
            return product_data[product]

    # Delivery
    if "delivery" in msg or "shipping" in msg:
        return "Standard delivery takes 3-5 business days."

    # Refund
    if "refund" in msg:
        return "Refunds are processed within 5-7 working days."

    # Return
    if "return" in msg:
        return "Products can be returned within 30 days."

    # Payment
    if "payment" in msg:
        return """
        We accept:
        • UPI
        • Credit Cards
        • Debit Cards
        • Net Banking
        • Cash on Delivery
        """

    # Order Status
    if "order" in msg or "status" in msg:
        return "Please provide your order ID for status tracking."

    return """
    I can help with:
    • Products
    • Delivery
    • Returns
    • Refunds
    • Payments
    • Order Status
    """

# ---------------------
# CHAT HISTORY
# ---------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 MiniStore Support Chatbot")

st.write("Ask me about products, delivery, refunds, and orders.")

# Display Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
prompt = st.chat_input("Type your question...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_response(prompt)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)