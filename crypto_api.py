import requests
from config import API_KEY

def fetch_price(symbol):
    url = "https://freecryptoapi.com/api/v1/getCryptoPrice"

    params = {
        "symbol": symbol,
        "apikey": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)
    except Exception as e:
        print("API ERROR:", e)
        return None

    if response.status_code != 200:
        print("API STATUS ERROR:", response.status_code)
        return None

    data = response.json()
    print("DEBUG API RESPONSE:", data)

    # Expected format:
    # {
    #   "data": {
    #       "BTC": { "price": 43210.55 }
    #   }
    # }

    if (
        isinstance(data, dict)
        and "data" in data
        and symbol in data["data"]
        and "price" in data["data"][symbol]
    ):
        return data["data"][symbol]["price"]

    return None
