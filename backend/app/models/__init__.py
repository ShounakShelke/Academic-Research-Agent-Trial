from datetime import datetime

from sqlalchemy import JSON, Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(160))
    role: Mapped[str] = mapped_column(String(120), default="Student Researcher")


class ResearchProject(Base):
    __tablename__ = "research_projects"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(300), index=True)
    domain: Mapped[str] = mapped_column(String(160), index=True)
    status: Mapped[str] = mapped_column(String(80), default="Active")
    progress: Mapped[int] = mapped_column(Integer, default=0)
    question: Mapped[str] = mapped_column(Text)
    created_at: Mapped[str] = mapped_column(String(40))
    updated_at: Mapped[str] = mapped_column(String(40))


class ResearchQuestion(Base):
    __tablename__ = "research_questions"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("research_projects.id"), index=True)
    question: Mapped[str] = mapped_column(Text)
    project: Mapped[ResearchProject] = relationship()


class Paper(Base):
    __tablename__ = "papers"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(400), index=True)
    authors: Mapped[list[str]] = mapped_column(JSON, default=list)
    venue: Mapped[str] = mapped_column(String(160))
    year: Mapped[int] = mapped_column(Integer, index=True)
    citations: Mapped[int] = mapped_column(Integer, default=0)
    source: Mapped[str] = mapped_column(String(160), index=True)
    doi: Mapped[str] = mapped_column(String(160), default="")
    abstract: Mapped[str] = mapped_column(Text)
    fields: Mapped[list[str]] = mapped_column(JSON, default=list)
    open_access: Mapped[bool] = mapped_column(Boolean, default=True)
    methodology: Mapped[str] = mapped_column(Text, default="")
    dataset: Mapped[str] = mapped_column(String(240), default="")
    metrics: Mapped[str] = mapped_column(Text, default="")
    findings: Mapped[str] = mapped_column(Text, default="")
    limitations: Mapped[str] = mapped_column(Text, default="")
    claims: Mapped[list[dict]] = mapped_column(JSON, default=list)


class PaperAuthor(Base):
    __tablename__ = "paper_authors"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    paper_id: Mapped[str] = mapped_column(ForeignKey("papers.id"), index=True)
    name: Mapped[str] = mapped_column(String(180), index=True)


class PaperExtraction(Base):
    __tablename__ = "paper_extractions"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    paper_id: Mapped[str] = mapped_column(ForeignKey("papers.id"), index=True)
    payload: Mapped[dict] = mapped_column(JSON, default=dict)


class Dataset(Base):
    __tablename__ = "datasets"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(260), index=True)
    source: Mapped[str] = mapped_column(String(200), index=True)
    license: Mapped[str] = mapped_column(String(80))
    size: Mapped[str] = mapped_column(String(80))
    rows: Mapped[int] = mapped_column(Integer)
    columns: Mapped[int] = mapped_column(Integer)
    task: Mapped[str] = mapped_column(String(260))
    quality_score: Mapped[str] = mapped_column(String(20))
    missing_values: Mapped[int] = mapped_column(Integer, default=0)
    temporal_structure: Mapped[str] = mapped_column(String(260))
    preview: Mapped[list[dict]] = mapped_column(JSON, default=list)


class DatasetColumn(Base):
    __tablename__ = "dataset_columns"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    dataset_id: Mapped[str] = mapped_column(ForeignKey("datasets.id"), index=True)
    name: Mapped[str] = mapped_column(String(120))
    dtype: Mapped[str] = mapped_column(String(80))
    missing: Mapped[int] = mapped_column(Integer, default=0)


class ResearchGap(Base):
    __tablename__ = "research_gaps"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("research_projects.id"), index=True)
    description: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)


class Hypothesis(Base):
    __tablename__ = "hypotheses"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("research_projects.id"), index=True)
    statement: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(80), default="Proposed")


class Experiment(Base):
    __tablename__ = "experiments"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(260), index=True)
    model: Mapped[str] = mapped_column(String(180))
    dataset: Mapped[str] = mapped_column(String(220))
    rmse: Mapped[str] = mapped_column(String(80))
    mae: Mapped[str] = mapped_column(String(80))
    r2: Mapped[str] = mapped_column(String(40))
    status: Mapped[str] = mapped_column(String(80))
    execution_time: Mapped[str] = mapped_column(String(80))
    parameters: Mapped[dict] = mapped_column(JSON, default=dict)


class ExperimentRun(Base):
    __tablename__ = "experiment_runs"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    experiment_id: Mapped[str] = mapped_column(ForeignKey("experiments.id"), index=True)
    metrics: Mapped[dict] = mapped_column(JSON, default=dict)
    status: Mapped[str] = mapped_column(String(80), default="completed")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Claim(Base):
    __tablename__ = "claims"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    claim: Mapped[str] = mapped_column(Text)
    source: Mapped[str] = mapped_column(String(260))
    span: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String(80), index=True)
    verifier: Mapped[str] = mapped_column(String(160))


class Evidence(Base):
    __tablename__ = "evidence"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    claim_id: Mapped[str] = mapped_column(ForeignKey("claims.id"), index=True)
    source: Mapped[str] = mapped_column(String(260))
    support: Mapped[str] = mapped_column(Text)
    score: Mapped[float] = mapped_column(Float)


class VerificationResult(Base):
    __tablename__ = "verification_results"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    claim_id: Mapped[str] = mapped_column(ForeignKey("claims.id"), index=True)
    status: Mapped[str] = mapped_column(String(80))
    confidence: Mapped[float] = mapped_column(Float)
    notes: Mapped[str] = mapped_column(Text, default="")


class AgentRun(Base):
    __tablename__ = "agent_runs"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String(180), index=True)
    role: Mapped[str] = mapped_column(String(200))
    status: Mapped[str] = mapped_column(String(80), index=True)
    progress: Mapped[int] = mapped_column(Integer, default=0)
    current_task: Mapped[str] = mapped_column(Text)
    logs: Mapped[list[str]] = mapped_column(JSON, default=list)
    latency_ms: Mapped[int] = mapped_column(Integer, default=0)
    tokens: Mapped[int] = mapped_column(Integer, default=0)


class ReproducibilityRecord(Base):
    __tablename__ = "reproducibility_records"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    experiment_id: Mapped[str] = mapped_column(ForeignKey("experiments.id"), index=True)
    environment_verified: Mapped[bool] = mapped_column(Boolean, default=True)
    reported_metric: Mapped[str] = mapped_column(String(120))
    reproduced_metric: Mapped[str] = mapped_column(String(120))
    delta: Mapped[str] = mapped_column(String(80))
    status: Mapped[str] = mapped_column(String(80), default="verified")


class ResearchSession(Base):
    __tablename__ = "research_sessions"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(220))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class ChatMessage(Base):
    __tablename__ = "chat_messages"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    session_id: Mapped[str] = mapped_column(ForeignKey("research_sessions.id"), index=True)
    role: Mapped[str] = mapped_column(String(40))
    content: Mapped[str] = mapped_column(Text)
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Notification(Base):
    __tablename__ = "notifications"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    body: Mapped[str] = mapped_column(Text)
    read: Mapped[bool] = mapped_column(Boolean, default=False)


class ResearchReport(Base):
    __tablename__ = "research_reports"
    id: Mapped[str] = mapped_column(String, primary_key=True)
    project_id: Mapped[str] = mapped_column(ForeignKey("research_projects.id"), index=True)
    markdown: Mapped[str] = mapped_column(Text)
    html: Mapped[str] = mapped_column(Text)
