from fastapi.testclient import TestClient

from app.main import app


def test_research_projects_and_stats():
    with TestClient(app) as client:
        projects = client.get("/api/research")
        stats = client.get("/api/research/stats")
    assert projects.status_code == 200
    assert len(projects.json()) >= 3
    assert stats.json()["activeProjects"] >= 3
