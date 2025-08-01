from flask import Flask, render_template, request, jsonify
import random
import nltk
from nltk.tokenize import word_tokenize
nltk.download('punkt')

app = Flask(__name__)

# Chatbot intents
intents = {
    "greeting": {
        "keywords": ["hi", "hello", "hey"],
        "responses": ["Hello! How was your day? Hope you're doing well."]
    },
    "order_status": {
        "keywords": ["track", "order", "status"],
        "responses": ["Please provide your order ID to check the status."]
    },
    "refund": {
        "keywords": ["refund", "return", "money back"],
        "responses": ["Refunds are processed within 5-7 business days after approval."]
    },
    "agent": {
        "keywords": ["agent", "human", "support"],
        "responses": ["Connecting you to a human agent. Please wait..."]
    },
    "question": {
        "keywords": ["question", "ask", "inquire"],
        "responses": ["Sure, go ahead. What's your question?"]
    },
    "goodbye": {
        "keywords": ["bye", "goodbye", "exit"],
        "responses": ["Goodbye! Have a great day."]
    },
    "fallback": {
        "responses": ["Sorry, I didn't understand. Please choose a valid option."]
    }
}

def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    return tokens

def get_intent(user_input):
    tokens = preprocess(user_input)
    for intent, data in intents.items():
        if intent == "fallback":
            continue
        for word in tokens:
            if word in data["keywords"]:
                return intent
    return "fallback"

def get_response(user_input):
    if user_input.isdigit():
        choice = int(user_input)
        mapping = {
            1: "order_status",
            2: "refund",
            3: "question",
            4: "agent",
            5: "goodbye"
        }
        intent = mapping.get(choice, "fallback")
    else:
        intent = get_intent(user_input)
    return random.choice(intents[intent]["responses"])

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['GET'])
def chatbot_reply():
    user_msg = request.args.get('msg')
    response = get_response(user_msg)
    return jsonify({"reply": response})

if __name__ == '__main__':
    app.run(debug=True)
