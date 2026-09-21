from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Dataset
from app.schemas import EDARequest, EDAResponse
from app.services.eda_service import EDAService

router = APIRouter(prefix="/api/eda", tags=["Exploratory Data Analysis"])

@router.post("", response_model=EDAResponse)
def perform_eda(eda_in: EDARequest, db: Session = Depends(get_db)):
    ds = db.query(Dataset).filter(Dataset.id == eda_in.dataset_id).first()
    if not ds:
        # Check by name prefix
        ds = db.query(Dataset).filter(Dataset.name.ilike(f"%{eda_in.dataset_id}%")).first()
        
    if not ds:
        raise HTTPException(status_code=404, detail=f"Dataset '{eda_in.dataset_id}' not found.")
        
    return EDAService.compute_eda(ds)
