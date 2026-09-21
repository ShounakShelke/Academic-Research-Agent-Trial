from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Dataset
from app.services.serializers import dataset_to_dict

router = APIRouter(prefix="/api/datasets", tags=["datasets"])


@router.get("")
def list_datasets(db: Session = Depends(get_db)):
    return [dataset_to_dict(item) for item in db.query(Dataset).all()]


@router.get("/{dataset_id}")
def get_dataset(dataset_id: str, db: Session = Depends(get_db)):
    item = db.get(Dataset, dataset_id)
    if not item:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset_to_dict(item)


@router.get("/{dataset_id}/schema")
def dataset_schema(dataset_id: str):
    return {"datasetId": dataset_id, "columns": ["unit", "cycle", "setting_1", "s2", "s3", "rul"]}


@router.get("/{dataset_id}/preview")
def dataset_preview(dataset_id: str, db: Session = Depends(get_db)):
    item = db.get(Dataset, dataset_id)
    if not item:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return item.preview


@router.get("/{dataset_id}/statistics")
def dataset_statistics(dataset_id: str, db: Session = Depends(get_db)):
    item = db.get(Dataset, dataset_id)
    if not item:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return {"rows": item.rows, "columns": item.columns, "missingValues": item.missing_values, "qualityScore": item.quality_score}
