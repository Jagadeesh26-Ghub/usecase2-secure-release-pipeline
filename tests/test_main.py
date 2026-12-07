from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Secure Release Pipeline API"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_missing_secret(monkeypatch):
    monkeypatch.delenv("APP_API_KEY", raising=False)

    response = client.get("/protected")

    assert response.status_code == 503


def test_wrong_api_key(monkeypatch):
    monkeypatch.setenv("APP_API_KEY", "correct-demo-key")

    response = client.get("/protected", headers={"x-api-key": "wrong-key"})

    assert response.status_code == 401


def test_correct_api_key(monkeypatch):
    monkeypatch.setenv("APP_API_KEY", "correct-demo-key")

    response = client.get("/protected", headers={"x-api-key": "correct-demo-key"})

    assert response.status_code == 200
    assert response.json()["message"] == "Authentication successful"
