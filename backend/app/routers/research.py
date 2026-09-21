from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ResearchProject
from app.services.serializers import project_to_dict

router = APIRouter(prefix="/api/research", tags=["research"])


@router.get("")
def list_projects(db: Session = Depends(get_db)):
    return [project_to_dict(item) for item in db.query(ResearchProject).all()]


@router.get("/stats")
def research_stats(db: Session = Depends(get_db)):
    projects = db.query(ResearchProject).count()
    return {
        "activeProjects": projects,
        "indexedLiterature": 1420,
        "knowledgeGraphEntities": 850,
        "verifiedClaims": 42,
        "updated": "today",
    }


@router.get("/{project_id}")
def get_project(project_id: str, db: Session = Depends(get_db)):
    item = db.get(ResearchProject, project_id)
    if not item:
        raise HTTPException(status_code=404, detail="Project not found")
    return project_to_dict(item)


@router.get("/{project_id}/gap")
def detect_gap(project_id: str):
    return {"projectId": project_id, "gap": "Uncertainty calibration is rarely linked to maintenance-cost-aware RL reward design.", "confidence": 0.88}


@router.get("/{project_id}/hypothesis")
def generate_hypothesis(project_id: str):
    return {"projectId": project_id, "hypothesis": "A risk-sensitive PPO policy with calibrated ensemble uncertainty will reduce late-maintenance failures on noisy C-MAPSS regimes."}


@router.get("/{project_id}/plan")
def project_plan(project_id: str):
    return {"projectId": project_id, "steps": ["literature.search", "dataset.profile", "baseline.run", "rl.policy.train", "claim.verify"]}
