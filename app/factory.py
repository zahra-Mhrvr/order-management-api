from flask import Flask

from app.config import DevelopmentConfig
from app.routes import main

def create_app():

    app = Flask(__name__)

    app.config.from_object(
        DevelopmentConfig
    )

    app.register_blueprint(main)

    return app