from flask import jsonify, render_template, request
from groq import BadRequestError
from .chat import generate_response, generate_response_with_memory
from logger import logger


def register_routes(app):
    @app.route("/")
    def index():
        logger.info("Serving index page")
        return render_template("index.html")

    @app.route("/chat", methods=["POST"])
    def chat():
        data = request.get_json(force=True)
        user_input = data.get("message", "")
        use_memory = data.get("use_memory", False)
        logger.info("Received chat request", extra={"memory_mode": use_memory, "user_message": user_input[:120]})

        if not user_input:
            logger.warning("Chat request missing message")
            return jsonify({"error": "No message provided."}), 400

        try:
            response_text = generate_response_with_memory(user_input) if use_memory else generate_response(user_input)
            logger.info("Generated chat response")
            return jsonify({"response": response_text})
        except RuntimeError as exc:
            logger.error("Chat response failed due to configuration error", exc_info=exc)
            return jsonify({"error": str(exc)}), 500
        except BadRequestError as exc:
            logger.error("Chat response failed due to Groq request error", exc_info=exc)
            return jsonify({"error": str(exc)}), 500
        except Exception:
            logger.exception("Failed to generate chat response")
            return jsonify({"error": "Internal server error."}), 500
