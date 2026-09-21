def test_research_projects_and_stats(client):
    projects = client.get("/api/research")
    stats = client.get("/api/research/stats")
    assert projects.status_code == 200
    assert len(projects.json()) >= 3
    assert stats.status_code == 200
    assert "active_projects" in stats.json()
