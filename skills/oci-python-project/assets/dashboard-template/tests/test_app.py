from fastapi.testclient import TestClient

from __PROJECT_SLUG__.app import app


def test_health() -> None:
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index() -> None:
    response = TestClient(app).get("/")
    assert response.status_code == 200
    assert "__PROJECT_NAME__" in response.text
