from fastapi import APIRouter, HTTPException
from app.schemas import StatTestRequest, StatTestResponse
from app.services.stats_service import StatisticsService

router = APIRouter(prefix="/api/statistics", tags=["Statistical Significance Testing"])

@router.post("/test", response_model=StatTestResponse)
def run_statistical_test_endpoint(req: StatTestRequest):
    try:
        return StatisticsService.run_statistical_test(
            test_type=req.test_type,
            group_a=req.group_a,
            group_b=req.group_b,
            alpha=req.alpha or 0.05
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
