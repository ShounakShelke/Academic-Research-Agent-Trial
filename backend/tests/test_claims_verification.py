from fastapi.testclient import TestClient

from app.main import app


def test_claim_verification():
    with TestClient(app) as client:
        claims = client.get("/api/claims")
        verify = client.post("/api/claims/ev-1/verify")
    assert claims.status_code == 200
    assert verify.json()["status"] == "VERIFIED_TRUE"
