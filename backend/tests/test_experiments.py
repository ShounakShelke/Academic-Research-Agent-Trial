from fastapi.testclient import TestClient

from app.main import app


def test_experiment_run():
    with TestClient(app) as client:
        response = client.post("/api/experiments/exp-001/run", json={"seed": 7})
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
