def test_datasets_and_eda(client):
    datasets = client.get("/api/datasets")
    assert datasets.status_code == 200
    assert len(datasets.json()) >= 8
    
    eda = client.post("/api/eda", json={"dataset_id": "ds-001"})
    assert eda.status_code == 200
    assert eda.json()["dataset_id"] == "ds-001"
    assert "descriptive_statistics" in eda.json()
