def detect_intent(user_input):
    text = user_input.lower()

    if "price" in text:
        intent = "price"
    elif "consensus" in text:
        intent = "consensus"
    elif "launch" in text or "year" in text:
        intent = "launch_year"
    else:
        intent = "unknown"

    coin = None
    if "bitcoin" in text:
        coin = "Bitcoin"
    elif "ethereum" in text:
        coin = "Ethereum"

    return coin, intent
