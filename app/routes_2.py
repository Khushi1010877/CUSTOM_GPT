from flask import Blueprint,render_template, request, jsonify
from .utils import format_response
from .chat import ChatMnager

main=Blueprint('main', __name__)

chat_manager = chatManager()

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/api/chat", methods=["POST"])
def chat():
    user_mesage = request.json.get("message", "")
    if not user_mesage:
        return jsonify({"error": "No message provided."}), 400
    
    ai_response = chat_manager.get_response(user_mesage)

    formatted_response = format_response(ai_response)

    return jsonify({"response": formatted_response})
