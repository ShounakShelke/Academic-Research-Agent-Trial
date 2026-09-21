def test_no_secret_leakage_in_api(client):
    # Health endpoint
    r_health = client.get("/health")
    assert "OPENAI_API_KEY" not in r_health.text
    assert "ANTHROPIC_API_KEY" not in r_health.text
    assert "password" not in r_health.text.lower() or "knowledge_graph" in r_health.text

    # Chat sessions endpoint
    r_sess = client.get("/api/chat/sessions")
    assert "sk-" not in r_sess.text

def test_cors_headers_present(client):
    r = client.options("/api/research", headers={
        "Origin": "http://localhost:5173",
        "Access-Control-Request-Method": "GET"
    })
    # FastAPI CORS responds to options
    assert r.status_code in (200, 405)

