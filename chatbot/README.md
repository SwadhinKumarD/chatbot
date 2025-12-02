# Chatbot with Sentiment Analysis

## Objective
A simple Python chatbot that maintains conversation history and performs
conversation-level and message-level sentiment analysis.

## How to Run
1. Install Python 3
2. Open a terminal or IDLE
3. Run:

    python main.py

4. Type messages.  
5. Type 'exit' to stop the conversation.

## Chosen Technologies
  Python 3 (no external libraries)
  Rule-based sentiment analysis using keyword matching

## Explanation of Sentiment Logic
Each user message is checked against a list of positive and negative words.
  If positive score > negative → Positive
  If negative score > positive → Negative
  Otherwise → Neutral

The overall sentiment is computed by summing all message sentiments.

## Tier 2 Implementation
  Sentiment for every user message  
  Displayed immediately  
  Stored per message  

## Extra Notes (Optional Features)
  Fully modular structure  
  Easy to extend with ML models in future
