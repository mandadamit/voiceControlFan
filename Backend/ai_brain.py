import spacy

nlp = spacy.load("en_core_web_sm")

def detect_intent(command):
    doc = nlp(command)
    text = command.lower()

    if "speed" in text:
        for token in doc:
            if token.like_num:
                try:
                    return {"action": "SET_SPEED", "value": int(token.text)}
                except:
                    pass

    if any(word in text for word in ["increase", "fast", "faster", "high"]):
        return {"action": "SPEED_UP"}

    if any(word in text for word in ["decrease", "slow", "slower", "low"]):
        return {"action": "SLOW_DOWN"}

    if any(word in text for word in ["hot", "heat", "garmi", "start", "on"]):
        return {"action": "ON"}

    if any(word in text for word in ["cold", "band", "off", "stop", "sardi", "thandi"]):
        return {"action": "OFF"}

    return {"action": "UNKNOWN"}