import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, Text, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

def utc_now():
    return datetime.datetime.now(datetime.timezone.utc)

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    role = Column(String(50), default="Student Researcher")
    created_at = Column(DateTime, default=utc_now)
    
    projects = relationship("ResearchProject", back_populates="creator", cascade="all, delete-orphan")
    notifications = relationship("Notification", back_populates="user", cascade="all, delete-orphan")

class ResearchProject(Base):
    __tablename__ = "research_projects"
    
    id = Column(String(50), primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    research_question = Column(Text, nullable=True)
    domain = Column(String(100), nullable=False, index=True)
    status = Column(String(50), default="PLANNING", index=True)
    progress = Column(Integer, default=0)
    created_by = Column(String(50), ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=utc_now)
    updated_at = Column(DateTime, default=utc_now, onupdate=utc_now)
    
    creator = relationship("User", back_populates="projects")
    questions = relationship("ResearchQuestion", back_populates="project", cascade="all, delete-orphan")
    papers = relationship("Paper", back_populates="project", cascade="all, delete-orphan")
    datasets = relationship("Dataset", back_populates="project", cascade="all, delete-orphan")
    gaps = relationship("ResearchGap", back_populates="project", cascade="all, delete-orphan")
    hypotheses = relationship("Hypothesis", back_populates="project", cascade="all, delete-orphan")
    experiments = relationship("Experiment", back_populates="project", cascade="all, delete-orphan")
    agent_runs = relationship("AgentRun", back_populates="project", cascade="all, delete-orphan")
    claims = relationship("Claim", back_populates="project", cascade="all, delete-orphan")
    reports = relationship("ResearchReport", back_populates="project", cascade="all, delete-orphan")

class ResearchQuestion(Base):
    __tablename__ = "research_questions"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=False, index=True)
    question = Column(Text, nullable=False)
    hypothesis = Column(Text, nullable=True)
    domain = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="questions")

class Paper(Base):
    __tablename__ = "papers"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    venue = Column(String(100), nullable=True)
    year = Column(Integer, nullable=True)
    citations = Column(Integer, default=0)
    source = Column(String(100), nullable=False)
    doi = Column(String(100), unique=True, index=True, nullable=True)
    abstract = Column(Text, nullable=False)
    fields = Column(JSON, default=list)
    open_access = Column(Boolean, default=True)
    source_type = Column(String(50), default="REAL")  # REAL or DEMO
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="papers")
    authors = relationship("PaperAuthor", back_populates="paper", cascade="all, delete-orphan")
    extraction = relationship("PaperExtraction", back_populates="paper", uselist=False, cascade="all, delete-orphan")
    claims = relationship("Claim", back_populates="paper", cascade="all, delete-orphan")

class PaperAuthor(Base):
    __tablename__ = "paper_authors"
    
    id = Column(String(50), primary_key=True, index=True)
    paper_id = Column(String(50), ForeignKey("papers.id"), nullable=False, index=True)
    name = Column(String(150), nullable=False)
    affiliation = Column(String(200), nullable=True)
    
    paper = relationship("Paper", back_populates="authors")

class PaperExtraction(Base):
    __tablename__ = "paper_extractions"
    
    id = Column(String(50), primary_key=True, index=True)
    paper_id = Column(String(50), ForeignKey("papers.id"), unique=True, nullable=False, index=True)
    problem = Column(Text, nullable=True)
    task = Column(String(150), nullable=True)
    method = Column(Text, nullable=True)
    datasets = Column(JSON, default=list)
    metrics = Column(Text, nullable=True)
    findings = Column(Text, nullable=True)
    limitations = Column(Text, nullable=True)
    future_work = Column(Text, nullable=True)
    confidence = Column(Float, default=0.90)
    created_at = Column(DateTime, default=utc_now)
    
    paper = relationship("Paper", back_populates="extraction")

class Dataset(Base):
    __tablename__ = "datasets"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=True, index=True)
    name = Column(String(150), nullable=False, index=True)
    description = Column(Text, nullable=True)
    domain = Column(String(100), nullable=True)
    source = Column(String(150), nullable=False)
    url = Column(String(255), nullable=True)
    license = Column(String(100), default="Public Domain")
    size = Column(String(50), default="0 MB")
    rows = Column(Integer, default=0)
    columns_count = Column(Integer, default=0)
    task = Column(String(150), nullable=True)
    quality_score = Column(String(50), default="95/100")
    missing_values = Column(Integer, default=0)
    temporal_structure = Column(String(200), nullable=True)
    status = Column(String(50), default="REGISTERED")
    schema_info = Column(JSON, default=dict)
    sample_data = Column(JSON, default=list)
    source_type = Column(String(50), default="REAL")
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="datasets")
    columns = relationship("DatasetColumn", back_populates="dataset", cascade="all, delete-orphan")
    experiments = relationship("Experiment", back_populates="dataset_rel")

class DatasetColumn(Base):
    __tablename__ = "dataset_columns"
    
    id = Column(String(50), primary_key=True, index=True)
    dataset_id = Column(String(50), ForeignKey("datasets.id"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    data_type = Column(String(50), nullable=False)
    missing_count = Column(Integer, default=0)
    mean = Column(Float, nullable=True)
    std = Column(Float, nullable=True)
    min_val = Column(Float, nullable=True)
    max_val = Column(Float, nullable=True)
    
    dataset = relationship("Dataset", back_populates="columns")

class ResearchGap(Base):
    __tablename__ = "research_gaps"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    supporting_papers = Column(JSON, default=list)
    confidence = Column(Float, default=0.88)
    status = Column(String(50), default="OPEN")
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="gaps")

class Hypothesis(Base):
    __tablename__ = "hypotheses"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=False, index=True)
    statement = Column(Text, nullable=False)
    variables = Column(JSON, default=dict)
    expected_outcome = Column(Text, nullable=True)
    evaluation_method = Column(Text, nullable=True)
    status = Column(String(50), default="PROPOSED")
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="hypotheses")

class Experiment(Base):
    __tablename__ = "experiments"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=False, index=True)
    dataset_id = Column(String(50), ForeignKey("datasets.id"), nullable=True, index=True)
    name = Column(String(200), nullable=False)
    model = Column(String(100), nullable=False)
    model_family = Column(String(50), default="ML")
    parameters = Column(JSON, default=dict)
    seed = Column(Integer, default=42)
    rmse = Column(String(50), nullable=True)
    mae = Column(String(50), nullable=True)
    r2 = Column(String(50), nullable=True)
    accuracy = Column(String(50), nullable=True)
    f1 = Column(String(50), nullable=True)
    metrics = Column(JSON, default=dict)
    runtime = Column(String(50), default="0.0s")
    status = Column(String(50), default="QUEUED")
    created_at = Column(DateTime, default=utc_now)
    completed_at = Column(DateTime, nullable=True)
    
    project = relationship("ResearchProject", back_populates="experiments")
    dataset_rel = relationship("Dataset", back_populates="experiments")
    runs = relationship("ExperimentRun", back_populates="experiment", cascade="all, delete-orphan")
    reproducibility = relationship("ReproducibilityRecord", back_populates="experiment", uselist=False, cascade="all, delete-orphan")

class ExperimentRun(Base):
    __tablename__ = "experiment_runs"
    
    id = Column(String(50), primary_key=True, index=True)
    experiment_id = Column(String(50), ForeignKey("experiments.id"), nullable=False, index=True)
    epoch = Column(Integer, default=1)
    loss = Column(Float, nullable=True)
    val_loss = Column(Float, nullable=True)
    step_metrics = Column(JSON, default=dict)
    created_at = Column(DateTime, default=utc_now)
    
    experiment = relationship("Experiment", back_populates="runs")

class Claim(Base):
    __tablename__ = "claims"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=True, index=True)
    paper_id = Column(String(50), ForeignKey("papers.id"), nullable=True, index=True)
    text = Column(Text, nullable=False)
    status = Column(String(50), default="PENDING_VERIFICATION")
    confidence = Column(Float, default=0.90)
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="claims")
    paper = relationship("Paper", back_populates="claims")
    evidence = relationship("Evidence", back_populates="claim", cascade="all, delete-orphan")
    verification_results = relationship("VerificationResult", back_populates="claim", cascade="all, delete-orphan")

class Evidence(Base):
    __tablename__ = "evidence"
    
    id = Column(String(50), primary_key=True, index=True)
    claim_id = Column(String(50), ForeignKey("claims.id"), nullable=False, index=True)
    source = Column(String(200), nullable=False)
    source_type = Column(String(50), default="PAPER")
    span = Column(Text, nullable=False)
    location = Column(String(100), nullable=True)
    confidence = Column(Float, default=0.92)
    verification_status = Column(String(50), default="VERIFIED_TRUE")
    verifier = Column(String(100), default="Reviewer Agent v2.4")
    created_at = Column(DateTime, default=utc_now)
    
    claim = relationship("Claim", back_populates="evidence")

class VerificationResult(Base):
    __tablename__ = "verification_results"
    
    id = Column(String(50), primary_key=True, index=True)
    claim_id = Column(String(50), ForeignKey("claims.id"), nullable=False, index=True)
    status = Column(String(50), default="SUPPORTED")
    method = Column(String(100), default="Deterministic Citation & Benchmark Cross-Check")
    details = Column(JSON, default=dict)
    verified_at = Column(DateTime, default=utc_now)
    
    claim = relationship("Claim", back_populates="verification_results")

class AgentRun(Base):
    __tablename__ = "agent_runs"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=True, index=True)
    agent_name = Column(String(100), nullable=False, index=True)
    role = Column(String(150), nullable=True)
    task = Column(Text, nullable=False)
    status = Column(String(50), default="running")
    progress = Column(Integer, default=0)
    input_payload = Column(JSON, default=dict)
    output_payload = Column(JSON, default=dict)
    confidence = Column(Float, default=0.95)
    runtime_ms = Column(Integer, default=240)
    logs = Column(JSON, default=list)
    errors = Column(Text, nullable=True)
    started_at = Column(DateTime, default=utc_now)
    completed_at = Column(DateTime, nullable=True)
    
    project = relationship("ResearchProject", back_populates="agent_runs")

class ReproducibilityRecord(Base):
    __tablename__ = "reproducibility_records"
    
    id = Column(String(50), primary_key=True, index=True)
    experiment_id = Column(String(50), ForeignKey("experiments.id"), unique=True, nullable=False, index=True)
    dataset_version = Column(String(50), default="v1.0")
    random_seed = Column(Integer, default=42)
    python_version = Column(String(50), default="3.11.8")
    dependencies = Column(JSON, default=dict)
    git_commit = Column(String(50), default="b8a4f91")
    configuration = Column(JSON, default=dict)
    reported_metric = Column(String(100), nullable=False)
    reproduced_metric = Column(String(100), nullable=False)
    delta = Column(String(50), nullable=False)
    status = Column(String(50), default="PASSED")
    details = Column(JSON, default=dict)
    created_at = Column(DateTime, default=utc_now)
    
    experiment = relationship("Experiment", back_populates="reproducibility")

class ResearchSession(Base):
    __tablename__ = "research_sessions"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=True, index=True)
    title = Column(String(200), default="New Research Session")
    model = Column(String(100), default="Claude 3.5 Sonnet")
    provider = Column(String(100), default="Anthropic")
    created_at = Column(DateTime, default=utc_now)
    
    messages = relationship("ChatMessage", back_populates="session", cascade="all, delete-orphan")

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    id = Column(String(50), primary_key=True, index=True)
    session_id = Column(String(50), ForeignKey("research_sessions.id"), nullable=False, index=True)
    sender_type = Column(String(20), nullable=False)
    cmd = Column(String(50), nullable=True)
    agent_name = Column(String(100), nullable=True)
    model_used = Column(String(100), nullable=True)
    content = Column(Text, nullable=False)
    summary = Column(Text, nullable=True)
    reasoning = Column(Text, nullable=True)
    tool_call = Column(Text, nullable=True)
    sources = Column(JSON, default=list)
    evidence = Column(Text, nullable=True)
    tokens = Column(Integer, default=0)
    latency = Column(String(50), default="0ms")
    status = Column(String(50), default="EXECUTED")
    created_at = Column(DateTime, default=utc_now)
    
    session = relationship("ResearchSession", back_populates="messages")

class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(String(50), primary_key=True, index=True)
    user_id = Column(String(50), ForeignKey("users.id"), nullable=True, index=True)
    title = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    type = Column(String(50), default="INFO")
    read = Column(Boolean, default=False)
    link = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=utc_now)
    
    user = relationship("User", back_populates="notifications")

class ResearchReport(Base):
    __tablename__ = "reports"
    
    id = Column(String(50), primary_key=True, index=True)
    project_id = Column(String(50), ForeignKey("research_projects.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    abstract = Column(Text, nullable=True)
    markdown_content = Column(Text, nullable=False)
    html_content = Column(Text, nullable=True)
    sections = Column(JSON, default=dict)
    created_at = Column(DateTime, default=utc_now)
    
    project = relationship("ResearchProject", back_populates="reports")
