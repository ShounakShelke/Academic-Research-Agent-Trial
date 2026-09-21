from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
import datetime
from app.database import get_db
from app.models import Experiment, Dataset, ReproducibilityRecord
from app.schemas import ExperimentOut, ExperimentCreate
from app.services.experiment_service import ExperimentService
from app.services.reproducibility_service import ReproducibilityService
from app.services.graph_service import GraphService

router = APIRouter(prefix="/api/experiments", tags=["Experiments"])

@router.get("", response_model=List[ExperimentOut])
def list_experiments(project_id: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Experiment)
    if project_id:
        query = query.filter(Experiment.project_id == project_id)
    return query.order_by(Experiment.created_at.desc()).all()

@router.get("/{experiment_id}", response_model=ExperimentOut)
def get_experiment(experiment_id: str, db: Session = Depends(get_db)):
    exp = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not exp:
        raise HTTPException(status_code=404, detail=f"Experiment '{experiment_id}' not found.")
    return exp

@router.post("", response_model=ExperimentOut, status_code=201)
def create_experiment(exp_in: ExperimentCreate, db: Session = Depends(get_db)):
    exp_id = f"exp-{uuid.uuid4().hex[:6]}"
    exp = Experiment(
        id=exp_id,
        project_id=exp_in.project_id,
        dataset_id=exp_in.dataset_id,
        name=exp_in.name,
        model=exp_in.model,
        model_family=exp_in.model_family or "ML",
        parameters=exp_in.parameters or {},
        seed=exp_in.seed or 42,
        status="QUEUED"
    )
    db.add(exp)
    db.commit()
    db.refresh(exp)
    return exp

@router.post("/{experiment_id}/run", response_model=ExperimentOut)
def run_experiment_endpoint(experiment_id: str, db: Session = Depends(get_db)):
    exp = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not exp:
        raise HTTPException(status_code=404, detail=f"Experiment '{experiment_id}' not found.")
        
    dataset = None
    if exp.dataset_id:
        dataset = db.query(Dataset).filter(Dataset.id == exp.dataset_id).first()
        
    # Execute actual model training & evaluation
    result = ExperimentService.run_experiment(exp, dataset)
    
    exp.status = result["status"]
    exp.rmse = result.get("rmse")
    exp.mae = result.get("mae")
    exp.r2 = result.get("r2")
    exp.accuracy = result.get("accuracy")
    exp.f1 = result.get("f1")
    exp.metrics = result.get("metrics", {})
    exp.runtime = result.get("runtime", "1.2s")
    exp.completed_at = datetime.datetime.utcnow()
    
    db.commit()
    db.refresh(exp)
    
    # Auto-generate reproducibility record
    ReproducibilityService.audit_experiment_reproducibility(exp.id, db)
    
    # Sync to Knowledge Graph
    GraphService.get_instance().add_node(
        node_id=exp.id,
        label=exp.name[:25],
        node_type="Experiment",
        properties={"model": exp.model, "rmse": exp.rmse}
    )
    
    return exp
