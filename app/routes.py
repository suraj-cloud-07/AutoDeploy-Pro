
import time

from flask import (
    Blueprint,
    Response,
    current_app,
    g,
    jsonify,
    request,
)
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)


main = Blueprint("main", __name__)


# Total HTTP requests, grouped by method, endpoint and status.
REQUEST_COUNT = Counter(
    "autodeploy_http_requests_total",
    "Total HTTP requests received by AutoDeploy Pro",
    ["method", "endpoint", "status"],
)


# Time taken to process HTTP requests.
REQUEST_LATENCY = Histogram(
    "autodeploy_http_request_duration_seconds",
    "HTTP request processing duration in seconds",
    ["method", "endpoint"],
)


# Number of HTTP requests currently being processed.
REQUESTS_IN_PROGRESS = Gauge(
    "autodeploy_http_requests_in_progress",
    "Number of HTTP requests currently being processed",
)


@main.before_app_request
def start_request_metrics():
    """Start tracking an incoming HTTP request."""

    g.request_start_time = time.perf_counter()
    REQUESTS_IN_PROGRESS.inc()


@main.after_app_request
def record_request_metrics(response):
    """Record request count and processing duration."""

    start_time = getattr(g, "request_start_time", None)

    if start_time is not None:
        duration = time.perf_counter() - start_time

        endpoint = (
            request.url_rule.rule
            if request.url_rule
            else "unmatched"
        )

        method = request.method
        status = str(response.status_code)

        REQUEST_COUNT.labels(
            method=method,
            endpoint=endpoint,
            status=status,
        ).inc()

        REQUEST_LATENCY.labels(
            method=method,
            endpoint=endpoint,
        ).observe(duration)

        REQUESTS_IN_PROGRESS.dec()

    return response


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
