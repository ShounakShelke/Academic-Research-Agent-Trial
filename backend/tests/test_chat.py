def test_chat(client):
    response = client.post("/api/chat", json={"message": "verify claim", "model": "Claude 3.5 Sonnet"})
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "EXECUTED"
    assert len(data["events"]) >= 1
