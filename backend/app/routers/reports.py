from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ResearchProject
from app.services.report_service import build_report
from app.services.serializers import project_to_dict

router = APIRouter(prefix="/api/report", tags=["reports"])


@router.get("")
def report(project_id: str = "proj-001", db: Session = Depends(get_db)):
    project = db.get(ResearchProject, project_id) or db.query(ResearchProject).first()
    return build_report(project_to_dict(project))
