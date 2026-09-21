def test_experiment_run(client):
    response = client.post("/api/experiments/exp-001/run")
    assert response.status_code == 200
    assert response.json()["status"] == "COMPLETED"
    assert "cycles" in response.json()["rmse"]
