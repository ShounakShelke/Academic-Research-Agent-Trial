from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from app.database import get_db
from app.models import Claim, Evidence
from app.schemas import ClaimOut, EvidenceOut, VerifyClaimRequest
from app.services.verification_service import VerificationService

router = APIRouter(prefix="/api/claims", tags=["Claims & Evidence Matrix"])

def format_claim_out(claim: Claim) -> ClaimOut:
    evidence_list = []
    if claim.evidence:
        for ev in claim.evidence:
            evidence_list.append(EvidenceOut(
                id=ev.id,
                claim_id=ev.claim_id,
                source=ev.source,
                source_type=ev.source_type,
                span=ev.span,
                location=ev.location,
                confidence=ev.confidence,
                verification_status=ev.verification_status,
                verifier=ev.verifier,
                created_at=ev.created_at
            ))
    return ClaimOut(
        id=claim.id,
        project_id=claim.project_id,
        paper_id=claim.paper_id,
        text=claim.text,
        status=claim.status,
        confidence=claim.confidence,
        created_at=claim.created_at,
        evidence=evidence_list
    )

@router.get("", response_model=List[ClaimOut])
def list_claims(project_id: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Claim)
    if project_id:
        query = query.filter(Claim.project_id == project_id)
    claims = query.order_by(Claim.created_at.desc()).all()
    return [format_claim_out(c) for c in claims]

@router.get("/{claim_id}", response_model=ClaimOut)
def get_claim(claim_id: str, db: Session = Depends(get_db)):
    claim = db.query(Claim).filter(Claim.id == claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail=f"Claim '{claim_id}' not found.")
    return format_claim_out(claim)

@router.get("/{claim_id}/evidence", response_model=List[EvidenceOut])
def get_claim_evidence(claim_id: str, db: Session = Depends(get_db)):
    ev_items = db.query(Evidence).filter(Evidence.claim_id == claim_id).all()
    return ev_items

@router.post("/{claim_id}/verify")
def verify_claim_endpoint(claim_id: str, db: Session = Depends(get_db)):
    try:
        ver_res = VerificationService.verify_claim(claim_id, db)
        return {
            "claim_id": claim_id,
            "status": ver_res.status,
            "method": ver_res.method,
            "details": ver_res.details
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

