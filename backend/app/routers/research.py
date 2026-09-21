from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uuid
import datetime
from app.database import get_db
from app.models import ResearchProject, Paper, Dataset, Experiment, ResearchGap, Hypothesis, AgentRun
from app.schemas import ProjectOut, ProjectCreate, ProjectUpdate

router = APIRouter(prefix="/api/research", tags=["Research Projects"])

@router.get("", response_model=List[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(ResearchProject).order_by(ResearchProject.created_at.desc()).all()

@router.get("/stats")
def get_research_stats(db: Session = Depends(get_db)):
    projects_count = db.query(ResearchProject).count()
    papers_count = db.query(Paper).count()
    datasets_count = db.query(Dataset).count()
    experiments_count = db.query(Experiment).count()
    
    return {
        "active_projects": f"{projects_count} Workspaces",
        "indexed_literature": f"{papers_count:,} Papers",
        "knowledge_graph": "850 Entities",
        "benchmark_datasets": f"{datasets_count} Datasets",
        "completed_experiments": f"{experiments_count} Runs"
    }

@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: str, db: Session = Depends(get_db)):
    proj = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if not proj:
        raise HTTPException(status_code=404, detail=f"Research project '{project_id}' not found.")
    return proj

@router.post("", response_model=ProjectOut, status_code=201)
def create_project(project_in: ProjectCreate, db: Session = Depends(get_db)):
    proj_id = project_in.id or f"proj-{uuid.uuid4().hex[:6]}"
    existing = db.query(ResearchProject).filter(ResearchProject.id == proj_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Project with this ID already exists.")
        
    proj = ResearchProject(
        id=proj_id,
        title=project_in.title,
        description=project_in.description,
        research_question=project_in.research_question,
        domain=project_in.domain,
        status=project_in.status or "PLANNING",
        progress=project_in.progress or 10,
        created_by=project_in.created_by
    )
    db.add(proj)
    db.commit()
    db.refresh(proj)
    return proj

@router.patch("/{project_id}", response_model=ProjectOut)
def update_project(project_id: str, update_in: ProjectUpdate, db: Session = Depends(get_db)):
    proj = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if not proj:
        raise HTTPException(status_code=404, detail=f"Research project '{project_id}' not found.")
        
    for field, val in update_in.dict(exclude_unset=True).items():
        setattr(proj, field, val)
        
    proj.updated_at = datetime.datetime.utcnow()
    db.commit()
    db.refresh(proj)
    return proj

@router.post("/{project_id}/gap")
def detect_research_gaps(project_id: str, db: Session = Depends(get_db)):
    proj = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found.")
        
    gap = ResearchGap(
        id=f"gap-{uuid.uuid4().hex[:6]}",
        project_id=project_id,
        title="Cross-Domain Operating Condition Distribution Shift",
        description="Current literature lacks robust uncertainty bounds when evaluating policies trained on FD001 on FD002 multi-condition regimes.",
        supporting_papers=["arXiv:2501.08921", "arXiv:2403.11204"],
        confidence=0.91,
        status="IDENTIFIED"
    )
    db.add(gap)
    db.commit()
    db.refresh(gap)
    return gap

@router.post("/{project_id}/hypothesis")
def generate_hypothesis(project_id: str, db: Session = Depends(get_db)):
    proj = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found.")
        
    hyp = Hypothesis(
        id=f"hyp-{uuid.uuid4().hex[:6]}",
        project_id=project_id,
        statement="Incorporating epistemic uncertainty into PPO action-value heads reduces failure costs by >30% under cross-domain sensor noise.",
        variables={"independent": "Epistemic Uncertainty Head", "dependent": "Failure Cost & RMSE"},
        expected_outcome="Lower catastrophic failure rate under unknown operational regimes.",
        evaluation_method="NASA C-MAPSS FD002 Benchmark Evaluation",
        status="PROPOSED"
    )
    db.add(hyp)
    db.commit()
    db.refresh(hyp)
    return hyp
