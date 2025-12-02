from flask import Flask, render_template, request, jsonify
from chatbot import VitaAIChatbot

app = Flask(__name__)
bot = VitaAIChatbot()


@app.route("/")
def index():
    # Render the main chat UI
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    AJAX endpoint for chat messages.
    Expects JSON: { "message": "user text" }
    Returns JSON: { "reply": "bot reply" }
    """
    data = request.get_json() or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Please type something so I can respond."})

    reply = bot.get_response(user_message)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    # debug=True only for development, remove / set False for production
    app.run(debug=True)
