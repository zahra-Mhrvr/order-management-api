import os


class DevelopmentConfig:

    DEBUG = True
    TESTING = False
    SECRET_KEY = "development-secret"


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