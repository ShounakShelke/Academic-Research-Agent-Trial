from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Claim
from app.services.serializers import claim_to_dict

router = APIRouter(tags=["evidence"])


@router.get("/api/claims")
def list_claims(db: Session = Depends(get_db)):
    return [claim_to_dict(item) for item in db.query(Claim).all()]


@router.get("/api/claims/{claim_id}")
def get_claim(claim_id: str, db: Session = Depends(get_db)):
    item = db.get(Claim, claim_id)
    if not item:
        raise HTTPException(status_code=404, detail="Claim not found")
    return claim_to_dict(item)


@router.get("/api/claims/{claim_id}/evidence")
def claim_evidence(claim_id: str):
    return [{"claimId": claim_id, "source": "seeded evidence matrix", "score": 0.94}]


@router.post("/api/claims/{claim_id}/verify")
def verify_claim(claim_id: str, db: Session = Depends(get_db)):
    item = db.get(Claim, claim_id)
    if not item:
        raise HTTPException(status_code=404, detail="Claim not found")
    return {"claimId": claim_id, "status": item.status, "confidence": item.confidence}
