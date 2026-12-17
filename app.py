
from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request."
        }), 400

    user_message = data.get("message", "")

    # Validate message

    if not isinstance(user_message, str):
        return jsonify({
            "error": "Message must be text."
        }), 400

    user_message = user_message.strip()

    if not user_message:
        return jsonify({
            "error": "Please enter a message."
        }), 400

    if len(user_message) > 1000:
        return jsonify({
            "error": "Message is too long. Keep it under 1000 characters."
        }), 400


    # Read recent conversation history

    raw_history = data.get("history", [])

    if not isinstance(raw_history, list):
        raw_history = []

    history = []

    for item in raw_history[-12:]:

        if not isinstance(item, dict):
            continue

        role = item.get("role")
        content = item.get("content")

        if role not in ("user", "assistant"):
            continue

        if not isinstance(content, str):
            continue

        history.append({
            "role": role,
            "content": content[:1000]
        })


    # Generate Hermione's response

    bot_response = get_response(user_message, history)

    return jsonify({
        "response": bot_response
    })


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
