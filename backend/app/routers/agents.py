from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AgentRun
from app.services.serializers import agent_to_dict

router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("/runs")
def list_runs(db: Session = Depends(get_db)):
    return [agent_to_dict(item) for item in db.query(AgentRun).all()]


@router.get("/runs/{run_id}")
def get_run(run_id: str, db: Session = Depends(get_db)):
    item = db.get(AgentRun, run_id)
    if not item:
        raise HTTPException(status_code=404, detail="Agent run not found")
    return agent_to_dict(item)


@router.post("/run")
def start_run(payload: dict | None = None):
    return {"status": "queued", "task": (payload or {}).get("task", "research_manager.dispatch")}
