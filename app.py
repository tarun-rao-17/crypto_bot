import streamlit as st
from bot.basic_bot import BasicBot
from bot.utils import load_keys

st.set_page_config(page_title="Binance Futures Testnet Bot", layout="centered")

st.title("📈 Binance Futures Testnet Trading Bot")
st.write("Place Market and Limit Orders on Testnet")

keys = load_keys()
bot = BasicBot(keys["API_KEY"], keys["API_SECRET"], testnet=True)

# Sidebar
st.sidebar.header("Order Settings")

symbol = st.sidebar.text_input("Trading Pair (e.g., BTCUSDT)", "BTCUSDT")

side = st.sidebar.selectbox("Order Side", ["BUY", "SELL"])

order_type = st.sidebar.selectbox("Order Type", ["MARKET", "LIMIT"])

quantity = st.sidebar.number_input(
    "Quantity",
    min_value=0.001,
    value=0.001,
    step=0.001,
    format="%.3f"
)


price = None
if order_type == "LIMIT":
    price = st.sidebar.number_input("Limit Price", min_value=0.1, value=50000.0)

if st.sidebar.button("Place Order"):
    st.write("🔄 Processing order...")

    if order_type == "MARKET":
        response = bot.place_market_order(symbol, side, quantity)
    else:
        response = bot.place_limit_order(symbol, side, quantity, price)

    st.subheader("Order Response")
    # Nicely format the order response: show a concise summary and the raw JSON in an expander
    if isinstance(response, dict) and response.get("error"):
        st.error(response.get("error"))
    else:
        status = response.get("status") if isinstance(response, dict) else None
        # Display a status banner when available
        if status:
            if str(status).upper() in ("FILLED", "CLOSED"):
                st.success(f"Order status: {status}")
            else:
                st.info(f"Order status: {status}")

        # Show a friendly summary of the most useful fields
        with st.expander("Order summary", expanded=True):
            cols = st.columns((2, 3))
            left, right = cols
            summary_keys = [
                "symbol",
                "orderId",
                "clientOrderId",
                "side",
                "type",
                "price",
                "avgPrice",
                "origQty",
                "executedQty",
                "status",
                "timeInForce",
            ]


            for k in summary_keys:
                v = response.get(k, "-") if isinstance(response, dict) else "-"
                left.write(f"**{k}**")
                right.write(v)

        # Always provide the full raw response in collapsible JSON
        with st.expander("Full response (raw JSON)"):
            try:
                st.json(response)
            except Exception:
                # Fallback to plain text if response isn't JSON-serializable by streamlit
                st.code(str(response))
