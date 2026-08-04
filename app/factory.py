from flask import Flask

from app.config import DevelopmentConfig
from app.routes import main
from app.api.products.routes import products_bp

def create_app():

    app = Flask(__name__)

    app.config.from_object(
        DevelopmentConfig
    )

    app.register_blueprint(main)
    app.register_blueprint(
        products_bp,
        url_prefix="/api"
    )

    return app