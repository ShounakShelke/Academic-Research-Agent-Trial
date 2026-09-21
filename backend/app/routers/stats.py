from fastapi import APIRouter

from app.schemas import StatisticsRequest
from app.services.stats_service import run_statistical_test

router = APIRouter(prefix="/api/statistics", tags=["statistics"])


@router.post("/test")
def statistical_test(request: StatisticsRequest):
    return run_statistical_test(request.a, request.b, request.test)
