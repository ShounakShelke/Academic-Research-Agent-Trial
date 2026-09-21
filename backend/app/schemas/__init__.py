from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime

# --- User Schemas ---
class UserBase(BaseModel):
    name: str
    email: str
    role: Optional[str] = "Student Researcher"

class UserCreate(UserBase):
    id: Optional[str] = None

class UserOut(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    created_at: datetime

# --- Project Schemas ---
class ProjectBase(BaseModel):
    title: str
    description: Optional[str] = None
    research_question: Optional[str] = None
    domain: str
    status: Optional[str] = "PLANNING"
    progress: Optional[int] = 0

class ProjectCreate(ProjectBase):
    id: Optional[str] = None
    created_by: Optional[str] = None

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    research_question: Optional[str] = None
    domain: Optional[str] = None
    status: Optional[str] = None
    progress: Optional[int] = None

class ProjectOut(ProjectBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    created_by: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

# --- Paper Schemas ---
class AuthorSchema(BaseModel):
    name: str
    affiliation: Optional[str] = None

class PaperExtractionSchema(BaseModel):
    problem: Optional[str] = None
    task: Optional[str] = None
    method: Optional[str] = None
    datasets: Optional[List[str]] = []
    metrics: Optional[str] = None
    findings: Optional[str] = None
    limitations: Optional[str] = None
    future_work: Optional[str] = None
    confidence: Optional[float] = 0.90

class PaperBase(BaseModel):
    title: str
    venue: Optional[str] = None
    year: Optional[int] = None
    citations: Optional[int] = 0
    source: str
    doi: Optional[str] = None
    abstract: str
    fields: Optional[List[str]] = []
    open_access: Optional[bool] = True
    source_type: Optional[str] = "REAL"

class PaperCreate(PaperBase):
    id: Optional[str] = None
    project_id: Optional[str] = None
    authors: Optional[List[str]] = []
    extraction: Optional[PaperExtractionSchema] = None

class PaperOut(PaperBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: Optional[str] = None
    created_at: datetime
    authors: Optional[List[str]] = []
    extraction: Optional[PaperExtractionSchema] = None
    claims_count: Optional[int] = 0

# --- Dataset Schemas ---
class DatasetBase(BaseModel):
    name: str
    description: Optional[str] = None
    domain: Optional[str] = None
    source: str
    url: Optional[str] = None
    license: Optional[str] = "Public Domain"
    size: Optional[str] = "0 MB"
    rows: Optional[int] = 0
    columns_count: Optional[int] = 0
    task: Optional[str] = None
    quality_score: Optional[str] = "95/100"
    missing_values: Optional[int] = 0
    temporal_structure: Optional[str] = None
    status: Optional[str] = "REGISTERED"
    source_type: Optional[str] = "REAL"

class DatasetCreate(DatasetBase):
    id: Optional[str] = None
    project_id: Optional[str] = None
    schema_info: Optional[Dict[str, Any]] = {}
    sample_data: Optional[List[Dict[str, Any]]] = []

class DatasetOut(DatasetBase):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: Optional[str] = None
    schema_info: Optional[Dict[str, Any]] = {}
    sample_data: Optional[List[Dict[str, Any]]] = []
    created_at: datetime

# --- EDA Schemas ---
class EDARequest(BaseModel):
    dataset_id: Optional[str] = None
    datasetId: Optional[str] = None

    def get_dataset_id(self) -> str:
        return self.dataset_id or self.datasetId or ""

class EDAResponse(BaseModel):
    dataset_id: str
    datasetId: Optional[str] = None
    dataset_name: str
    row_count: int
    column_count: int
    missing_values_count: int
    duplicate_count: int
    numeric_columns: List[str]
    categorical_columns: List[str]
    descriptive_statistics: Dict[str, Dict[str, float]]
    correlation_matrix: Dict[str, Dict[str, float]]
    sensor_variances: Dict[str, float]
    outliers_detected: Dict[str, int]
    data_quality_score: str
    qualityScore: Optional[str] = None
    leakage_warnings: List[str]
    time_series_properties: Optional[Dict[str, Any]] = None

# --- Experiment Schemas ---
class ExperimentCreate(BaseModel):
    project_id: str
    dataset_id: Optional[str] = None
    name: str
    model: str
    model_family: Optional[str] = "ML"
    parameters: Optional[Dict[str, Any]] = {}
    seed: Optional[int] = 42

class ExperimentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: str
    dataset_id: Optional[str] = None
    name: str
    model: str
    model_family: str
    parameters: Dict[str, Any]
    seed: int
    rmse: Optional[str] = None
    mae: Optional[str] = None
    r2: Optional[str] = None
    accuracy: Optional[str] = None
    f1: Optional[str] = None
    metrics: Dict[str, Any]
    runtime: str
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None

# --- Knowledge Graph Schemas ---
class GraphNode(BaseModel):
    id: str
    label: str
    type: str
    year: Optional[int] = None
    color: Optional[str] = None
    properties: Optional[Dict[str, Any]] = {}

class GraphEdge(BaseModel):
    source: str
    target: str
    label: str
    weight: Optional[float] = 1.0

class GraphResponse(BaseModel):
    nodes: List[GraphNode]
    edges: List[GraphEdge]

class GraphStats(BaseModel):
    total_nodes: int
    total_relationships: int
    papers_count: int
    methods_count: int
    datasets_count: int
    claims_count: int
    institutions_count: int

# --- Claim & Evidence Schemas ---
class EvidenceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    claim_id: str
    source: str
    source_type: str
    span: str
    location: Optional[str] = None
    confidence: float
    verification_status: str
    verifier: str
    created_at: datetime

class ClaimOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: Optional[str] = None
    paper_id: Optional[str] = None
    text: str
    status: str
    confidence: float
    created_at: datetime
    evidence: Optional[List[EvidenceOut]] = []

class VerifyClaimRequest(BaseModel):
    claim_id: str

# --- Reproducibility Schemas ---
class ReproducibilityRecordOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    experiment_id: str
    dataset_version: str
    random_seed: int
    python_version: str
    dependencies: Dict[str, str]
    git_commit: str
    configuration: Dict[str, Any]
    reported_metric: str
    reproduced_metric: str
    delta: str
    status: str
    details: Dict[str, Any]
    created_at: datetime

# --- Agent Run Schemas ---
class AgentRunOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: Optional[str] = None
    agent_name: str
    role: Optional[str] = None
    task: str
    status: str
    progress: int
    confidence: float
    runtime_ms: int
    logs: List[str]
    errors: Optional[str] = None
    started_at: datetime
    completed_at: Optional[datetime] = None

class RunAgentRequest(BaseModel):
    agent_name: str
    task: str
    project_id: Optional[str] = None
    input_payload: Optional[Dict[str, Any]] = {}

# --- Chat & Session Schemas ---
class ChatMessageIn(BaseModel):
    session_id: Optional[str] = None
    message: str
    project_id: Optional[str] = None
    model: Optional[str] = "Claude 3.5 Sonnet"
    provider: Optional[str] = "Anthropic"
    attachments: Optional[List[str]] = []

class ChatEvent(BaseModel):
    type: str
    name: str
    status: str
    output: Optional[str] = None

class ChatResponse(BaseModel):
    session_id: str
    message_id: str
    message: str
    summary: str
    reasoning: str
    tool_call: Optional[str] = None
    toolCall: Optional[str] = None
    events: List[ChatEvent] = []
    sources: List[str] = []
    evidence: Optional[str] = None
    tokens: int
    latency: str
    status: str

# --- Notification Schemas ---
class NotificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    title: str
    message: str
    type: str
    read: bool
    link: Optional[str] = None
    created_at: datetime

# --- Report Schemas ---
class GenerateReportRequest(BaseModel):
    project_id: str
    format: Optional[str] = "markdown"

class ReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    project_id: str
    title: str
    abstract: Optional[str] = None
    markdown_content: str
    html_content: Optional[str] = None
    created_at: datetime

# --- Statistical Test Schemas ---
class StatTestRequest(BaseModel):
    test_type: str
    group_a: List[float]
    group_b: List[float]
    alpha: Optional[float] = 0.05

class StatTestResponse(BaseModel):
    test_type: str
    statistic: float
    p_value: float
    is_significant: bool
    effect_size_cohens_d: Optional[float] = None
    confidence_interval_95: Optional[List[float]] = None
    sample_sizes: Dict[str, int]
    interpretation: str
