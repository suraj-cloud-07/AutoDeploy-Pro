import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-only-key")

    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"

    APP_NAME = os.getenv(
        "APP_NAME",
        "AutoDeploy Pro"
    )

    APP_VERSION = os.getenv(
        "APP_VERSION",
        "1.0.0"
    )


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False