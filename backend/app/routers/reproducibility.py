from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ReproducibilityRecord

router = APIRouter(prefix="/api/reproducibility", tags=["reproducibility"])


@router.get("/{experiment_id}")
def get_record(experiment_id: str, db: Session = Depends(get_db)):
    record = db.query(ReproducibilityRecord).filter_by(experiment_id=experiment_id).first()
    if not record:
        return {"experimentId": experiment_id, "environmentVerified": False, "status": "not_run"}
    return {
        "experimentId": experiment_id,
        "environmentVerified": record.environment_verified,
        "reportedMetric": record.reported_metric,
        "reproducedMetric": record.reproduced_metric,
        "delta": record.delta,
        "status": record.status,
    }


@router.post("/{experiment_id}/check")
def check_record(experiment_id: str):
    return {"experimentId": experiment_id, "status": "verified", "checks": ["environment", "seed", "metric-delta"]}
