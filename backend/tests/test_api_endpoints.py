def test_api_projects_endpoints(client):
    # List projects
    r = client.get("/api/research")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    
    # Create project
    create_payload = {
        "title": "API Test Project",
        "domain": "Natural Language Processing",
        "description": "Testing FastAPI endpoints",
        "research_question": "Does API testing work?"
    }
    r_create = client.post("/api/research", json=create_payload)
    assert r_create.status_code == 201
    proj_id = r_create.json()["id"]
    
    # Get project by ID
    r_get = client.get(f"/api/research/{proj_id}")
    assert r_get.status_code == 200
    assert r_get.json()["title"] == "API Test Project"

def test_api_datasets_and_eda(client):
    r_ds = client.get("/api/datasets")
    assert r_ds.status_code == 200
    
    # Run EDA
    r_eda = client.post("/api/eda", json={"dataset_id": "ds-001"})
    assert r_eda.status_code == 200
    data = r_eda.json()
    assert "correlation_matrix" in data
    assert "descriptive_statistics" in data

def test_api_experiments_endpoints(client):
    r_exp = client.get("/api/experiments")
    assert r_exp.status_code == 200
    
    # Create experiment
    exp_in = {
        "project_id": "proj-001",
        "dataset_id": "ds-001",
        "name": "API Test Experiment",
        "model": "Random Forest",
        "model_family": "ML"
    }
    r_create = client.post("/api/experiments", json=exp_in)
    assert r_create.status_code == 201
    exp_id = r_create.json()["id"]
    
    # Run experiment
    r_run = client.post(f"/api/experiments/{exp_id}/run")
    assert r_run.status_code == 200
    assert r_run.json()["status"] == "COMPLETED"

