from kb_manager import find_coin, update_price
from crypto_api import fetch_price
from intent_detector import detect_intent
from config import CACHE_EXPIRY_MINUTES
from datetime import datetime, timezone

def is_stale(timestamp):
    if not timestamp:
        return True
    ts = datetime.fromisoformat(timestamp)
    diff = datetime.now(timezone.utc) - ts
    return diff.total_seconds() > CACHE_EXPIRY_MINUTES * 60

def main_logic(user_input):
    """
    Input: user_input string
    Output: tuple (answer, source, confidence)
    """
    coin_name, intent = detect_intent(user_input)

    if not coin_name or intent == "unknown":
        return ("INSUFFICIENT DATA – Not found in Knowledge Base or API", None, 0.0)

    coin = find_coin(coin_name)
    if not coin:
        return ("INSUFFICIENT DATA – Not found in Knowledge Base or API", None, 0.0)

    # METADATA FROM KB
    if intent in ["consensus", "launch_year"]:
        value = coin.get(intent)
        if value:
            return (value, "Knowledge Base", 0.95)
        else:
            return ("INSUFFICIENT DATA – Not found in Knowledge Base or API", None, 0.0)

    # PRICE LOGIC (KB → API)
    if intent == "price":
        if coin["last_price"] and not is_stale(coin["price_timestamp"]):
            return (coin["last_price"], "Knowledge Base", 0.9)
        else:
            price = fetch_price(coin["symbol"])
            if not price:
                return ("INSUFFICIENT DATA – Not found in Knowledge Base or API", None, 0.0)
            else:
                update_price(coin_name, price)
                return (price, "FreeCryptoAPI", 0.85)

    # Fallback unknown intent
    return ("INSUFFICIENT DATA – Not found in Knowledge Base or API", None, 0.0)
