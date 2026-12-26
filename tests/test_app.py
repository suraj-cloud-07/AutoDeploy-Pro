
import pytest

from app import create_app
from app.routes import (
    REQUEST_COUNT,
    REQUEST_LATENCY,
    REQUESTS_IN_PROGRESS,
)


@pytest.fixture
def client():
    """Create a Flask test client."""

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["application"] == "AutoDeploy Pro"
    assert data["version"] == "1.0.0"
    assert data["status"] == "running"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_metrics_endpoint(client):
    response = client.get("/metrics")

    assert response.status_code == 200

    metrics = response.get_data(as_text=True)

    assert "autodeploy_http_requests_total" in metrics
    assert "autodeploy_http_request_duration_seconds" in metrics
    assert "autodeploy_http_requests_in_progress" in metrics


def test_unknown_endpoint(client):
    response = client.get("/unknown")

    assert response.status_code == 404


def test_development_configuration(monkeypatch):
    monkeypatch.setenv("APP_ENV", "development")

    app = create_app()

    assert app.config["DEBUG"] is True


def test_production_configuration(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")

    app = create_app()

    assert app.config["DEBUG"] is False


def test_fallback_configuration(monkeypatch):
    monkeypatch.setenv("APP_ENV", "staging")

    app = create_app()

    assert app.config["APP_NAME"] == "AutoDeploy Pro"


def test_request_counter_records_health_request(client):
    client.get("/health")

    sample = REQUEST_COUNT.labels(
        method="GET",
        endpoint="/health",
        status="200",
    )

    assert sample._value.get() >= 1


def test_request_latency_is_recorded(client):
    client.get("/health")

    sample = REQUEST_LATENCY.labels(
        method="GET",
        endpoint="/health",
    )

    assert sample._sum.get() > 0


def test_in_progress_requests_return_to_zero(client):
    initial_value = REQUESTS_IN_PROGRESS._value.get()

    response = client.get("/health")

    assert response.status_code == 200
    assert REQUESTS_IN_PROGRESS._value.get() == initial_value


def test_unknown_route_is_recorded(client):
    client.get("/not-found")

    sample = REQUEST_COUNT.labels(
        method="GET",
        endpoint="unmatched",
        status="404",
    )

    assert sample._value.get() >= 1
