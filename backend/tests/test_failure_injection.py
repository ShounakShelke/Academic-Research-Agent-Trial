def test_failure_injection_nonexistent_dataset(client):
    r = client.post("/api/eda", json={"dataset_id": "nonexistent-dataset-id"})
    assert r.status_code == 404
    assert "not found" in r.json()["detail"].lower()

def test_failure_injection_invalid_experiment_run(client):
    r = client.post("/api/experiments/nonexistent-exp-id/run")
    assert r.status_code == 404
    assert "not found" in r.json()["detail"].lower()

def test_failure_injection_invalid_claim_verification(client):
    r = client.post("/api/claims/nonexistent-claim/verify")
    assert r.status_code == 404

