from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Experiment
from app.schemas import ExperimentRunRequest
from app.services.experiment_service import run_experiment
from app.services.serializers import experiment_to_dict

router = APIRouter(prefix="/api/experiments", tags=["experiments"])


@router.get("")
def list_experiments(db: Session = Depends(get_db)):
    return [experiment_to_dict(item) for item in db.query(Experiment).all()]


@router.get("/{experiment_id}")
def get_experiment(experiment_id: str, db: Session = Depends(get_db)):
    item = db.get(Experiment, experiment_id)
    if not item:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return experiment_to_dict(item)


@router.post("/{experiment_id}/run")
def run_experiment_endpoint(experiment_id: str, request: ExperimentRunRequest = ExperimentRunRequest(), db: Session = Depends(get_db)):
    item = db.get(Experiment, experiment_id)
    if not item:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return run_experiment(experiment_to_dict(item), request.seed)


@router.get("/{experiment_id}/metrics")
def experiment_metrics(experiment_id: str, db: Session = Depends(get_db)):
    item = db.get(Experiment, experiment_id)
    if not item:
        raise HTTPException(status_code=404, detail="Experiment not found")
    return {"rmse": item.rmse, "mae": item.mae, "r2": item.r2}
