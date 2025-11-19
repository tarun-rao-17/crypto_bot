#📈 Binance Futures Testnet Trading Bot

A simple, modular trading bot built using Python, python-binance, and a Streamlit UI.
This bot allows you to place Market and Limit orders on Binance Futures Testnet (USDT-M), with full logging and API error reporting.

🚀 Features

✔ Connects to Binance Futures Testnet
✔ Supports Market and Limit orders
✔ Supports Buy and Sell sides
✔ Streamlit web interface
✔ Reusable bot class (BasicBot)
✔ Logging of all API requests, responses, and errors
✔ Safe API key loading from configuration file
✔ Error-handling and response printing
✔ Clean project structure

🗂 Project Structure

trading_bot/
│── main.py
│── app.py                 # Streamlit UI
│── requirements.txt
│
├── bot/
│   ├── __init__.py
│   ├── basic_bot.py       # Trading bot core logic
│   ├── utils.py           # Helpers, validation, logging setup
│
├── config/
│   ├── __init__.py
│   ├── keys.json          # API keys (ignored by Git)
│
└── logs/
    └── bot.log            # Log file


🔐 API Keys Setup

Create a file at:
config/keys.json

📦 Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/binance-testnet-trading-bot.git
cd binance-testnet-trading-bot


2️⃣ Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Mac / Linux
venv\Scripts\activate           # Windows


3️⃣ Install dependencies
pip install -r requirements.txt


▶️ Running the Bot via Streamlit UI
streamlit run app.py

