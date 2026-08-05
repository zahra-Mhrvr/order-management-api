import os


class DevelopmentConfig:

    DEBUG = True
    TESTING = False
    SECRET_KEY = "development-secret"

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///order_management.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False


class TestingConfig:

    DEBUG = False
    TESTING = True
    SECRET_KEY = "testing-secret"


class ProductionConfig:

    DEBUG = False
    TESTING = False
    SECRET_KEY = os.environ.get(
        "SECRET_KEY"
    )