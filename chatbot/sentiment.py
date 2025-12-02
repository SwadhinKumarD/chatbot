
positive_words = [
    "good", "great", "happy", "better", "love", "excellent", "nice", "awesome",
    "fantastic", "improved", "satisfied", "fine"
]

negative_words = [
    "bad", "sad", "angry", "upset", "terrible", "worst", "disappoint",
    "hate", "poor", "horrible", "not good", "unhappy", "problem"
]

def analyze_sentiment(message: str) -> str:
    """Returns Positive, Negative, or Neutral sentiment for a message."""
    msg = message.lower()

    score = 0
    for word in positive_words:
        if word in msg:
            score += 1
    for word in negative_words:
        if word in msg:
            score -= 1

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"


def overall_sentiment(sentiments_list: list) -> str:
    """Returns overall sentiment direction for entire conversation."""
    score = 0
    for s in sentiments_list:
        if s == "Positive":
            score += 1
        elif s == "Negative":
            score -= 1

    if score > 0:
        return "Positive – overall satisfaction"
    elif score < 0:
        return "Negative – general dissatisfaction"
    else:
        return "Neutral – mixed feelings"
