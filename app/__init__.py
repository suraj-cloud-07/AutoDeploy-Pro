import os

from flask import Flask

from app.config import (
    Config,
    DevelopmentConfig,
    ProductionConfig
)

from app.logging_config import configure_logging
from app.routes import main


def create_app():

    configure_logging()

    app = Flask(__name__)

    environment = os.getenv(
        "APP_ENV",
        "development"
    ).lower()

    if environment == "production":
        app.config.from_object(ProductionConfig)

    elif environment == "development":
        app.config.from_object(DevelopmentConfig)

    else:
        app.config.from_object(Config)

    app.register_blueprint(main)

    app.logger.info(
        "AutoDeploy Pro application initialized"
    )

    return app