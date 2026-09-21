from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import GenerateReportRequest, ReportOut
from app.services.report_service import ReportService

router = APIRouter(prefix="/api/report", tags=["Research Reports"])

@router.post("", response_model=ReportOut)
def generate_report_endpoint(req: GenerateReportRequest, db: Session = Depends(get_db)):
    try:
        return ReportService.generate_report(req.project_id, db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
