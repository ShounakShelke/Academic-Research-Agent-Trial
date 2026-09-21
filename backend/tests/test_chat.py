from fastapi.testclient import TestClient

from app.main import app


def test_chat():
    with TestClient(app) as client:
        response = client.post("/api/chat", json={"message": "verify claim", "model": "test-model"})
    assert response.status_code == 200
    assert response.json()["toolCall"].startswith("evidence.verify")
