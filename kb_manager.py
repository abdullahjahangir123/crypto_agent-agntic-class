import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KB_FILE = os.path.join(BASE_DIR, "kb.json")

def load_kb():
    with open(KB_FILE, "r") as f:
        return json.load(f)

def save_kb(data):
    with open(KB_FILE, "w") as f:
        json.dump(data, f, indent=2)

def find_coin(coin_name):
    kb = load_kb()
    for coin in kb["coins"]:
        if coin["coin"].lower() == coin_name.lower():
            return coin
    return None

def update_price(coin_name, price):
    kb = load_kb()
    for coin in kb["coins"]:
        if coin["coin"].lower() == coin_name.lower():
            coin["last_price"] = price
            coin["price_timestamp"] = datetime.now(timezone.utc).isoformat()
    save_kb(kb)