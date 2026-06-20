from flask import Flask, render_template, request, jsonify

from config import Config
from services.chat_service import get_response

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/chat")
def chat():
    return render_template("chat.html")


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json()
    user_message = data.get("message", "")
    language = data.get("language", "en")

    reply = get_response(user_message, language)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=Config.DEBUG)
    