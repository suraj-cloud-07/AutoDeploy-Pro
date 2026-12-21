
import pytest

from app import create_app


@pytest.fixture
def client():
    """Create a Flask test client."""

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    """Test the home endpoint."""

    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["application"] == "AutoDeploy Pro"
    assert data["version"] == "1.0.0"
    assert data["status"] == "running"


def test_health_endpoint(client):
    """Test application health."""

    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"


def test_metrics_endpoint(client):
    """Test Prometheus metrics."""

    response = client.get("/metrics")

    assert response.status_code == 200

    assert (
        "autodeploy_http_requests_total"
        in response.get_data(as_text=True)
    )


def test_unknown_endpoint(client):
    """Test that unknown routes return 404."""

    response = client.get("/unknown")

    assert response.status_code == 404


def test_development_configuration(monkeypatch):
    """Verify development configuration."""

    monkeypatch.setenv("APP_ENV", "development")

    app = create_app()

    assert app.config["DEBUG"] is True


def test_production_configuration(monkeypatch):
    """Verify production configuration."""

    monkeypatch.setenv("APP_ENV", "production")

    app = create_app()

    assert app.config["DEBUG"] is False

def test_fallback_configuration(monkeypatch):
    """Verify fallback configuration."""

    monkeypatch.setenv("APP_ENV", "staging")

    app = create_app()

    assert app.config["APP_NAME"] == "AutoDeploy Pro"