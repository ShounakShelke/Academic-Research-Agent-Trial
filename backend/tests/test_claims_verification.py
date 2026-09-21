from app.models import Claim, Evidence
from app.services.verification_service import VerificationService

def test_claims_verification_with_evidence(db_session):
    claim = Claim(id="c-ver-test-1", text="Multi-agent pipelines reduce citation hallucinations", status="PENDING", confidence=0.95)
    db_session.add(claim)
    db_session.commit()
    
    evidence = Evidence(
        id="ev-ver-test-1",
        claim_id="c-ver-test-1",
        source="arXiv:2501.08921 (Section 4.2)",
        span="88% reduction in invalid citation references (p < 0.001).",
        confidence=0.96,
        verification_status="VERIFIED_TRUE"
    )
    db_session.add(evidence)
    db_session.commit()
    
    ver_res = VerificationService.verify_claim("c-ver-test-1", db_session)
    assert ver_res.status == "SUPPORTED"
    assert ver_res.details["evidence_count"] == 1
    assert ver_res.details["mean_confidence"] == 0.96

def test_claims_verification_without_evidence_is_unsupported(db_session):
    claim_empty = Claim(id="c-ver-empty", text="Unsupported ungrounded claim", status="PENDING")
    db_session.add(claim_empty)
    db_session.commit()
    
    ver_res = VerificationService.verify_claim("c-ver-empty", db_session)
    assert ver_res.status == "UNSUPPORTED"
