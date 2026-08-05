from flask import Flask

from app.config import DevelopmentConfig
from app.routes import main
from app.api.products.routes import products_bp
from app.api.orders.routes import orders_bp
from app.api.auth.routes import auth_bp
from app.extensions import db, migrate

def create_app():

    app = Flask(__name__)

    app.config.from_object(
        DevelopmentConfig
    )
    db.init_app(app)

    from app.infrastructure.models import ProductModel

    migrate.init_app(
        app,
        db
    )

    app.register_blueprint(main)
    app.register_blueprint(
        products_bp,
        url_prefix="/api"
    )

    app.register_blueprint(
    orders_bp,
    url_prefix="/api"
    ) 
    app.register_blueprint(
    auth_bp,
    url_prefix="/api"
    )  
    return app
