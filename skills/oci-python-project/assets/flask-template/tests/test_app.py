from __PROJECT_SLUG__.app import app


def test_health() -> None:
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}
