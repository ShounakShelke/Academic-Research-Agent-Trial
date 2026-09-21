from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Dataset
from app.services.eda_service import profile_dataset
from app.services.serializers import dataset_to_dict

router = APIRouter(prefix="/api/eda", tags=["eda"])


@router.post("")
def run_eda(payload: dict | None = None, db: Session = Depends(get_db)):
    dataset_id = (payload or {}).get("datasetId", "ds-001")
    item = db.get(Dataset, dataset_id)
    if not item:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return profile_dataset(dataset_to_dict(item))
