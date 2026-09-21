from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models import AgentRun
from app.schemas import AgentRunOut, RunAgentRequest
from app.services.agent_manager import AgentManager

router = APIRouter(prefix="/api/agents", tags=["AI Agents"])

@router.get("/runs", response_model=List[AgentRunOut])
def list_agent_runs(project_id: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(AgentRun)
    if project_id:
        query = query.filter(AgentRun.project_id == project_id)
    return query.order_by(AgentRun.started_at.desc()).all()

@router.get("/runs/{run_id}", response_model=AgentRunOut)
def get_agent_run(run_id: str, db: Session = Depends(get_db)):
    run = db.query(AgentRun).filter(AgentRun.id == run_id).first()
    if not run:
        raise HTTPException(status_code=404, detail=f"Agent run '{run_id}' not found.")
    return run

@router.post("/run", response_model=AgentRunOut)
def run_agent_task(req: RunAgentRequest, db: Session = Depends(get_db)):
    return AgentManager.execute_agent_task(
        agent_name=req.agent_name,
        task=req.task,
        project_id=req.project_id,
        input_payload=req.input_payload,
        db=db
    )
