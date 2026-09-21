from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from app.database import get_db
from app.models import Dataset, DatasetColumn
from app.schemas import DatasetOut, DatasetCreate
from app.services.eda_service import EDAService
from app.services.graph_service import GraphService

router = APIRouter(prefix="/api/datasets", tags=["Datasets"])

@router.get("", response_model=List[DatasetOut])
def list_datasets(project_id: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Dataset)
    if project_id:
        query = query.filter(Dataset.project_id == project_id)
    return query.order_by(Dataset.created_at.desc()).all()

@router.get("/{dataset_id}", response_model=DatasetOut)
def get_dataset(dataset_id: str, db: Session = Depends(get_db)):
    ds = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not ds:
        raise HTTPException(status_code=404, detail=f"Dataset with ID '{dataset_id}' not found.")
    return ds

@router.get("/{dataset_id}/schema")
def get_dataset_schema(dataset_id: str, db: Session = Depends(get_db)):
    ds = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not ds:
        raise HTTPException(status_code=404, detail="Dataset not found.")
    return {
        "dataset_id": ds.id,
        "name": ds.name,
        "columns_count": ds.columns_count,
        "schema": ds.schema_info or {
            "unit_nr": "int64",
            "time_cycles": "float64",
            "op_setting_1": "float64",
            "op_setting_2": "float64",
            "op_setting_3": "float64",
            "s1_to_s21": "float64 (21 sensor channels)",
            "RUL_target": "float64 (Remaining Useful Life)"
        }
    }

@router.get("/{dataset_id}/preview")
def get_dataset_preview(dataset_id: str, db: Session = Depends(get_db)):
    ds = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not ds:
        raise HTTPException(status_code=404, detail="Dataset not found.")
        
    df = EDAService.generate_synthetic_dataset_df(ds)
    return {
        "dataset_id": ds.id,
        "rows_total": ds.rows,
        "preview_rows": df.head(10).to_dict(orient="records")
    }

@router.get("/{dataset_id}/statistics")
def get_dataset_statistics(dataset_id: str, db: Session = Depends(get_db)):
    ds = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not ds:
        raise HTTPException(status_code=404, detail="Dataset not found.")
    return EDAService.compute_eda(ds)

@router.post("", response_model=DatasetOut, status_code=201)
def register_dataset(ds_in: DatasetCreate, db: Session = Depends(get_db)):
    ds_id = ds_in.id or f"ds-{uuid.uuid4().hex[:6]}"
    existing = db.query(Dataset).filter(Dataset.id == ds_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Dataset with this ID already exists.")
        
    ds = Dataset(
        id=ds_id,
        project_id=ds_in.project_id,
        name=ds_in.name,
        description=ds_in.description,
        domain=ds_in.domain,
        source=ds_in.source,
        url=ds_in.url,
        license=ds_in.license or "Public Domain",
        size=ds_in.size or "100 MB",
        rows=ds_in.rows or 1000,
        columns_count=ds_in.columns_count or 10,
        task=ds_in.task,
        quality_score=ds_in.quality_score or "95/100",
        missing_values=ds_in.missing_values or 0,
        temporal_structure=ds_in.temporal_structure,
        status=ds_in.status or "REGISTERED",
        schema_info=ds_in.schema_info or {},
        sample_data=ds_in.sample_data or [],
        source_type=ds_in.source_type or "REAL"
    )
    db.add(ds)
    db.commit()
    db.refresh(ds)
    
    # Sync to Knowledge Graph
    GraphService.get_instance().add_node(
        node_id=ds.id,
        label=ds.name[:25],
        node_type="Dataset",
        properties={"source": ds.source, "size": ds.size}
    )
    
    return ds
