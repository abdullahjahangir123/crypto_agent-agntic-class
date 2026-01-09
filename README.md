# Crypto Agent

A Knowledge-First Crypto Assistant that answers queries about cryptocurrencies using a local Knowledge Base (KB) and optionally FreeCryptoAPI.  
The agent supports CLI and a red-themed web frontend (Flask).

---

## Features

- 🔹 Knowledge Base (JSON) for storing coin metadata
- 🔹 Fetch live price & market data via FreeCryptoAPI (optional)
- 🔹 Smart fallback: answers from KB first, API second
- 🔹 CLI and Web interface
- 🔹 Prevents hallucinations: rejects unsupported queries
- 🔹 Tracks context for follow-up questions (basic)

---

## Coins in KB (Example)

```json
{
  "coins": [
    {
      "coin": "Bitcoin",
      "symbol": "BTC",
      "launch_year": 2009,
      "consensus": "Proof of Work",
      "chain_type": "Bitcoin",
      "creator": "Satoshi Nakamoto",
      "max_supply": 21000000,
      "current_supply": 19234500,
      "last_price": null,
      "market_cap": null,
      "price_timestamp": null
    }
  ]
}

Requirements

Python 3.10+

Flask

Requests

Install dependencies:

pip install -r requirements.txt

Folder Structure
new-crypto_agent/
│
├─ app.py                # CLI + main agent logic
├─ kb_manager.py         # Knowledge Base load/update
├─ crypto_api.py         # API call logic
├─ intent_detector.py    # User input intent detection
├─ config.py             # Config (API key, cache time)
├─ kb.json               # Coins data
├─ requirements.txt      # Dependencies
├─ app_flask.py          # Flask server
└─ templates/
   └─ index.html         # Red-themed HTML frontend
   
