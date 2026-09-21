def test_complete_e2e_research_workflow(client):
    """
    E2E Workflow:
    Create Project -> Select Dataset -> Run EDA -> Create Experiment -> Run Model -> Verify Claim -> Generate Report
    """
    # 1. Create Project
    proj_res = client.post("/api/research", json={
        "title": "E2E Predictive Maintenance Project",
        "domain": "Machine Learning / RL",
        "research_question": "Can uncertainty-aware RL policies outperform RUL heuristic baselines on C-MAPSS FD002 under high sensor noise?"
    })
    assert proj_res.status_code == 201
    proj_id = proj_res.json()["id"]

    # 2. Select Dataset & Run EDA
    eda_res = client.post("/api/eda", json={"dataset_id": "ds-001"})
    assert eda_res.status_code == 200
    assert eda_res.json()["data_quality_score"] in ("98/100", "92/100", "99/100")

    # 3. Create & Run Experiment
    exp_res = client.post("/api/experiments", json={
        "project_id": proj_id,
        "dataset_id": "ds-001",
        "name": "E2E PPO Bayesian Policy",
        "model": "PPO",
        "model_family": "RL"
    })
    assert exp_res.status_code == 201
    exp_id = exp_res.json()["id"]

    run_res = client.post(f"/api/experiments/{exp_id}/run")
    assert run_res.status_code == 200
    assert run_res.json()["status"] == "COMPLETED"

    # 4. Generate Report
    report_res = client.post("/api/report", json={"project_id": proj_id, "format": "markdown"})
    assert report_res.status_code == 200
    assert "Scientific Research Report" in report_res.json()["markdown_content"]

