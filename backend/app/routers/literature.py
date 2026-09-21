from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Paper
from app.services.serializers import paper_to_dict

router = APIRouter(tags=["literature"])


@router.get("/api/papers")
def list_papers(db: Session = Depends(get_db)):
    return [paper_to_dict(item) for item in db.query(Paper).order_by(Paper.year.desc()).all()]


@router.get("/api/papers/{paper_id}")
def get_paper(paper_id: str, db: Session = Depends(get_db)):
    item = db.get(Paper, paper_id)
    if not item:
        raise HTTPException(status_code=404, detail="Paper not found")
    return paper_to_dict(item)


@router.get("/api/papers/{paper_id}/extract")
def extract_paper(paper_id: str, db: Session = Depends(get_db)):
    item = db.get(Paper, paper_id)
    if not item:
        raise HTTPException(status_code=404, detail="Paper not found")
    return {"paperId": paper_id, "methodology": item.methodology, "findings": item.findings, "claims": item.claims}


@router.get("/api/papers/{paper_id}/graph")
def paper_graph(paper_id: str):
    return {"paperId": paper_id, "neighbors": ["n2", "n3", "n6"]}


@router.get("/api/literature/search")
def search_literature(q: str = Query("", min_length=0), db: Session = Depends(get_db)):
    query = f"%{q.lower()}%"
    if not q:
        papers = db.query(Paper).all()
    else:
        papers = db.query(Paper).filter(Paper.title.ilike(query) | Paper.abstract.ilike(query) | Paper.source.ilike(query)).all()
    return [paper_to_dict(item) for item in papers]
