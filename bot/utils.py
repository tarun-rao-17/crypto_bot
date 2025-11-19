import json
import logging
def load_keys():
    with open("config/keys.json") as f:
        return json.load(f)


def setup_logger():
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
        filename="logs/bot.log",
        
    )

    return logging.getLogger("bot") 