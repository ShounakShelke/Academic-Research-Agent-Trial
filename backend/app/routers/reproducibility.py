from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import ReproducibilityRecord, Experiment
from app.schemas import ReproducibilityRecordOut
from app.services.reproducibility_service import ReproducibilityService

router = APIRouter(prefix="/api/reproducibility", tags=["Reproducibility"])

@router.get("/{experiment_id}", response_model=ReproducibilityRecordOut)
def get_reproducibility_record(experiment_id: str, db: Session = Depends(get_db)):
    rec = db.query(ReproducibilityRecord).filter(ReproducibilityRecord.experiment_id == experiment_id).first()
    if not rec:
        # Generate on the fly
        try:
            rec = ReproducibilityService.audit_experiment_reproducibility(experiment_id, db)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    return rec

@router.post("/{experiment_id}/check", response_model=ReproducibilityRecordOut)
def check_reproducibility(experiment_id: str, db: Session = Depends(get_db)):
    try:
        return ReproducibilityService.audit_experiment_reproducibility(experiment_id, db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
