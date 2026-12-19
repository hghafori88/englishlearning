from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_liveness_returns_service_metadata() -> None:
    response = client.get("/api/v1/health/live")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "English Learning API"
    assert payload["version"] == "0.1.0"


def test_root_exposes_health_path() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["health"] == "/api/v1/health/live"
