from bot.basic_bot import BasicBot
from bot.utils import load_keys

def main():
    keys = load_keys()
    bot = BasicBot(keys["API_KEY"], keys["API_SECRET"])

    print("CLI not required — use Streamlit UI instead.")

if __name__ == "__main__":
    main()
