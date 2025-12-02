# main.py
from sentiment import analyze_sentiment, overall_sentiment
from chatbot import chatbot_response

def main():
    print("Chatbot: Hello! How can I help you today?")
    conversation = []
    sentiments = []

    while True:
        user = input("You: ")

        if user.lower() == "exit":
            break

        
        sent = analyze_sentiment(user)
        sentiments.append(sent)

        print(f"→ Sentiment: {sent}")

        bot = chatbot_response(user)
        print(f"Chatbot: {bot}")

        
        conversation.append(("User", user, sent))
        conversation.append(("Chatbot", bot))

    print("\nFinal Output:")
    overall = overall_sentiment(sentiments)
    print(f"Overall conversation sentiment: {overall}")


if __name__== "__main__":
    main()
