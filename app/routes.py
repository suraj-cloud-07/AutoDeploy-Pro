from flask import Blueprint, current_app, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from flask import Response


main = Blueprint("main", __name__)

REQUEST_COUNT = Counter(
    "autodeploy_http_requests_total",
    "Total HTTP requests received by AutoDeploy Pro"
)


@main.before_app_request
def count_requests():
    REQUEST_COUNT.inc()


@main.route("/", methods=["GET"])
def home():

    current_app.logger.info("Home endpoint accessed")

    return jsonify({
        "application": current_app.config["APP_NAME"],
        "version": current_app.config["APP_VERSION"],
        "status": "running",
        "message": "Welcome to AutoDeploy Pro"
    }), 200


@main.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy"
    }), 200


@main.route("/metrics", methods=["GET"])
def metrics():

    return Response(
        generate_latest(),
        content_type=CONTENT_TYPE_LATEST
    )