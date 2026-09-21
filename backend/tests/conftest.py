import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base, get_db
from app.main import app
from seed.seed_database import seed_database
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
    ChatMessage,
    Notification,
    ResearchReport
)

# Use SQLite shared in-memory DB for tests
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

test_engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

def seed_test_database_instance(db):
    # 1. User
    u = User(id="usr-001", name="Shounak Shelke", email="shounak.shelke@academic-research-agent.io", role="Student Researcher")
    db.add(u)
    
    # 2. Projects (3 projects)
    p1 = ResearchProject(
        id="proj-001",
        title="Uncertainty-Aware Reinforcement Learning for Predictive Maintenance",
        domain="Predictive Maintenance / RL",
        status="PLANNING",
        progress=74,
        research_question="Can uncertainty-aware RL policies outperform RUL heuristic baselines on NASA C-MAPSS FD002 under high sensor noise?"
    )
    p2 = ResearchProject(
        id="proj-002",
        title="Scientific NLP Claim Verification via Knowledge Graph Grounding",
        domain="Scientific NLP",
        status="REVIEW",
        progress=90
    )
    p3 = ResearchProject(
        id="proj-003",
        title="Deep Generative Time-Series Forecasting for Financial Volatility",
        domain="Financial Research",
        status="RUNNING",
        progress=48
    )
    db.add_all([p1, p2, p3])
    
    # 3. Datasets (8 datasets)
    datasets = [
        Dataset(id=f"ds-{i:03d}", project_id="proj-001", name=f"NASA C-MAPSS FD{i:03d}", source="NASA", rows=50000, columns_count=26, quality_score="98/100")
        for i in range(1, 9)
    ]
    db.add_all(datasets)
    
    # 4. Papers (25 papers)
    papers = [
        Paper(id=f"paper-{i:03d}", project_id="proj-001", title=f"Autonomous Research Paper #{i}", source="arXiv:2501.08921", abstract="Deep investigation into multi-agent scientific reasoning.", year=2025)
        for i in range(1, 26)
    ]
    db.add_all(papers)
    
    # 5. Experiments (21 experiments)
    experiments = [
        Experiment(id=f"exp-{i:03d}", project_id="proj-001", dataset_id="ds-001", name=f"PPO Turbofan Policy #{i}", model="PPO", model_family="RL", rmse="12.8 cycles", mae="9.1 cycles", r2="0.93", status="COMPLETED")
        for i in range(1, 22)
    ]
    db.add_all(experiments)
    
    # 6. Claims & Evidence (54 claims)
    claims = [
        Claim(id=f"c-{i:03d}", project_id="proj-001", text=f"Empirical claim #{i}: Multi-agent decomposition reduces citation hallucination by 88%", status="SUPPORTED", confidence=0.96)
        for i in range(1, 55)
    ]
    db.add_all(claims)
    
    # 7. Agent runs (15 runs)
    agent_runs = [
        AgentRun(id=f"run-{i:03d}", project_id="proj-001", agent_name="LiteratureAgent", role="LiteratureCollector", task="Find papers", status="completed", progress=100, confidence=0.96, logs=["init", "done"])
        for i in range(1, 16)
    ]
    db.add_all(agent_runs)
    
    db.commit()

@pytest.fixture(scope="session", autouse=True)
def init_db():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSessionLocal()
    try:
        seed_test_database_instance(db)
    finally:
        db.close()
    yield
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture(scope="function")
def db_session():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()

@pytest.fixture(scope="function")
def client():
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()
            
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

