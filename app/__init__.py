from flask import Flask
from logger import logger
from dotenv import load_dotenv
from .routes import register_routes


load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.logger.handlers = logger.handlers
    app.logger.setLevel(logger.level)
    register_routes(app)
    return app


app = create_app()
