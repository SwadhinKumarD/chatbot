
def chatbot_response(user_input: str) -> str:
    
    text = user_input.lower()

    if "sad" in text or "upset" in text or "bad" in text:
        return "I'm sorry to hear that. I’ll try my best to help."
    elif "good" in text or "happy" in text or "better" in text:
        return "That's great to know! Happy to hear that."
    elif "problem" in text:
        return "Let me know your problem. I’m here to help."
    else:
        return "I understand. Please tell me more."
