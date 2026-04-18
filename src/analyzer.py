def analyze_post(text):
    keywords = {
        "attack": 3,
        "exploit": 4,
        "breach": 5,
        "leak": 4,
        "vulnerability": 5,
        "hack": 3,
        "malware": 5,
        "phishing": 5,
        "ddos": 4
    }

    score = 0
    text = text.lower()

    for word, value in keywords.items():
        if word in text:
            score += value

    return score