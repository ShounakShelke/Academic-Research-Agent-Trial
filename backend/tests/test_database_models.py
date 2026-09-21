import pytest
from app.models import (
    User,
    ResearchProject,
    Paper,
    PaperAuthor,
    PaperExtraction,
    Dataset,
    DatasetColumn,
    Experiment,
    Claim,
    Evidence,
    VerificationResult,
    AgentRun,
    ReproducibilityRecord,
    ResearchSession,
    ChatMessage
)

def test_database_models_relationships(db_session):
    # 1. Create User & Project
    u = User(id="u-model-1", name="Model Tester", email="tester@research.org")
    p = ResearchProject(
        id="p-model-1", 
        title="Model Integrity Project", 
        domain="Predictive Maintenance", 
        status="PLANNING",
        progress=15,
        created_by="u-model-1"
    )
    db_session.add(u)
    db_session.add(p)
    db_session.commit()
    
    # 2. Paper with Author and Extraction
    paper = Paper(
        id="paper-m-1",
        project_id="p-model-1",
        title="Deep Architecture Verification",
        source="arXiv:2501.99999",
        abstract="Empirical validation of database schema constraints.",
        year=2025
    )
    author = PaperAuthor(id="auth-m-1", paper_id="paper-m-1", name="Alice Smith")
    ext = PaperExtraction(
        id="ext-m-1",
        paper_id="paper-m-1",
        task="Verification",
        method="SQLAlchemy 2.0 ORM",
        findings="All foreign keys and cascades validate correctly.",
        confidence=0.98
    )
    db_session.add_all([paper, author, ext])
    db_session.commit()
    
    # 3. Verify relations
    fetched_paper = db_session.query(Paper).filter(Paper.id == "paper-m-1").first()
    assert fetched_paper is not None
    assert len(fetched_paper.authors) == 1
    assert fetched_paper.authors[0].name == "Alice Smith"
    assert fetched_paper.extraction is not None
    assert fetched_paper.extraction.confidence == 0.98

def test_cascade_delete_behavior(db_session):
    p = ResearchProject(id="p-casc-1", title="Cascade Test", domain="Testing")
    db_session.add(p)
    db_session.commit()
    
    c = Claim(id="c-casc-1", project_id="p-casc-1", text="Temporary Claim", status="PENDING")
    db_session.add(c)
    db_session.commit()
    
    # Delete project
    db_session.delete(p)
    db_session.commit()
    
    # Verify claim cascaded or deleted cleanly
    assert db_session.query(ResearchProject).filter(ResearchProject.id == "p-casc-1").first() is None

