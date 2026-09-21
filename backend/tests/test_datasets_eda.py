from fastapi.testclient import TestClient

from app.main import app


def test_datasets_and_eda():
    with TestClient(app) as client:
        datasets = client.get("/api/datasets")
        eda = client.post("/api/eda", json={"datasetId": "ds-001"})
    assert datasets.status_code == 200
    assert datasets.json()[0]["qualityScore"]
    assert eda.json()["datasetId"] == "ds-001"
