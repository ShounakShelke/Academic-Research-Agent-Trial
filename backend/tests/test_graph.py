from fastapi.testclient import TestClient

from app.main import app


def test_graph_payload():
    with TestClient(app) as client:
        response = client.get("/api/graph")
    payload = response.json()
    assert payload["nodes"]
    assert payload["edges"]
