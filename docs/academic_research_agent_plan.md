# ARIA — Academic Research Intelligence & Analysis Agent

## 1. Vision

Build a verification-centered academic research agent that can move from:

**Research Question → Literature → Structured Knowledge → Research Gap → Hypothesis → Dataset → EDA → Experiment → Statistics → Verification → Reproduction → Report**

**Core research question:** Can explicit evidence tracing, verification, reproducibility checks and research-workflow optimization make autonomous data-driven research more reliable than simpler LLM-only research agents?

The project is not a generic chatbot or Deep Research clone. Its research contribution should be **verification + reproducibility + scientific decision-making**.

---

## 2. Target First Benchmark

Use five research tasks:

1. **Time-series / predictive maintenance** — NASA C-MAPSS or another public prognostics dataset.
2. **Scientific NLP** — citation intent, claim classification, or scientific text classification.
3. **Tabular ML** — public UCI/OpenML classification/regression.
4. **Reinforcement Learning** — predictive maintenance or resource-allocation environment.
5. **Paper reproduction** — public paper with accessible data/code.

This allows the platform to demonstrate NLP, time series, ML, neural networks, EDA, data analytics and RL without forcing every technique into every experiment.

---

# 3. System Architecture

```text
                         USER
                          │
                          ▼
             React + TypeScript Workspace
                          │
                          ▼
                  FastAPI API Layer
                          │
                          ▼
                 Research Manager Agent
                          │
        ┌─────────────────┼──────────────────┐
        ▼                 ▼                  ▼
 Literature Agent    Dataset Agent      Experiment Agent
        │                 │                  │
        ▼                 ▼                  ▼
 Paper/NLP Agent       EDA Agent        ML / NN / RL
        │                 │                  │
        └─────────────────┼──────────────────┘
                          ▼
                  Knowledge Graph
                       Neo4j
                          │
                          ▼
                 Evidence / RAG Layer
                          │
                          ▼
              Statistics + Verification
                          │
             ┌────────────┴────────────┐
             ▼                         ▼
       Reviewer Agent          Reproduction Agent
             │                         │
             └────────────┬────────────┘
                          ▼
                   Research Finding
                          │
                          ▼
                Report / Paper / Ledger
```

---

# 4. Technology Stack

## Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- shadcn/ui
- TanStack Query
- React Router
- Recharts or Plotly
- React Flow
- Monaco Editor
- Lucide Icons

## Backend

- Python
- FastAPI
- Pydantic v2
- Uvicorn
- Background jobs
- SSE/WebSockets for live agent progress

## AI / ML

- pandas
- NumPy
- SciPy
- scikit-learn
- XGBoost / LightGBM
- PyTorch
- Hugging Face Transformers
- sentence-transformers
- statsmodels
- SHAP
- Gymnasium
- Stable-Baselines3
- optional PyTorch Geometric

## Storage

### MongoDB
Use for:
- research projects
- papers
- extracted text
- datasets
- experiment runs
- agent traces
- metrics
- generated reports
- evidence records
- time-series experiment data

### Neo4j
Use for:
- Paper
- Author
- Method
- Dataset
- Metric
- Task
- Finding
- Limitation
- Claim
- Experiment
- Research Area
- Institution

## Compute

### Databricks Free Edition
Use for:
- ingestion
- SQL
- ETL
- feature engineering
- analytics
- large preprocessing jobs where quotas permit

### Google Colab
Use for:
- GPU training
- deep learning
- RL experiments

### Jupyter
Use for:
- EDA
- reproducible experiments
- research notebooks
- diagnostics

---

# 5. Frontend Design System

## Design direction

**Scientific command center + modern developer/research tool.**

Do not make it look like a generic ChatGPT clone.

The UI should emphasize:
- evidence
- provenance
- experiments
- graphs
- metrics
- reproducibility
- agent state

## Dark theme

- Background: `#0B1020`
- Surface: `#111827`
- Elevated surface: `#172033`
- Border: `#263247`
- Primary: `#6C63FF`
- Secondary: `#22D3EE`
- Success: `#22C55E`
- Warning: `#F59E0B`
- Danger: `#EF4444`
- Info: `#38BDF8`
- Text: `#F8FAFC`
- Muted: `#94A3B8`

## Light theme

- Background: `#F8FAFC`
- Surface: `#FFFFFF`
- Surface-alt: `#F1F5F9`
- Border: `#E2E8F0`
- Text: `#0F172A`
- Muted: `#64748B`

## Accent themes

Allow:
- Indigo / Violet
- Cyan / Teal
- Blue
- Emerald
- Amber
- Rose
- Slate monochrome

## Fonts

Primary:
- Inter

Technical:
- JetBrains Mono

Optional editorial:
- Source Serif 4

Use:
- headings: Inter 600–700
- body: Inter 400–500
- code: JetBrains Mono 400–500

## UI patterns

Use:
- research cards
- evidence drawers
- experiment timelines
- graph explorers
- status chips
- progress steppers
- source panels
- side-by-side paper comparison
- metric cards
- chart panels
- agent logs
- model comparison tables
- confidence indicators
- claim → evidence links

Avoid excessive gradients, glassmorphism and unnecessary animation.

---

# 6. Main Frontend Routes

```text
/
    Project overview

/research/new
    Create research question

/research/:id
    Research command center

/papers
    Paper library

/datasets
    Dataset registry

/experiments
    Experiment ledger

/agents
    Agent execution monitor

/knowledge-graph
    Neo4j graph explorer

/settings
    Providers, API keys and preferences
```

## Research command center

Tabs:

1. Overview
2. Literature
3. Research Gap
4. Knowledge Graph
5. Datasets
6. EDA
7. Experiments
8. Results
9. Verification
10. Reproduction
11. Report

---

# 7. Backend Repository Structure

```text
backend/
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── research.py
│   │   ├── papers.py
│   │   ├── datasets.py
│   │   ├── experiments.py
│   │   ├── agents.py
│   │   ├── verification.py
│   │   ├── graph.py
│   │   └── reports.py
│   ├── agents/
│   │   ├── manager.py
│   │   ├── literature.py
│   │   ├── extraction.py
│   │   ├── gap.py
│   │   ├── dataset.py
│   │   ├── eda.py
│   │   ├── experiment.py
│   │   ├── nlp.py
│   │   ├── timeseries.py
│   │   ├── ml.py
│   │   ├── nn.py
│   │   ├── rl.py
│   │   ├── reviewer.py
│   │   └── reproducibility.py
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── db/
│   ├── pipelines/
│   ├── verification/
│   ├── prompts/
│   └── utils/
├── tests/
└── requirements.txt
```

---

# 8. Agent Architecture

## Research Manager

Controls:
- task decomposition
- state
- agent routing
- approvals
- error recovery

## Literature Agent

Does:
- scholarly search
- source ranking
- deduplication
- metadata collection

## Paper Extraction Agent

Extracts:
- research question
- methodology
- dataset
- features
- baselines
- metrics
- findings
- limitations
- future work
- claims
- citations

## Research Gap Agent

Finds:
- missing experiments
- contradictions
- under-tested conditions
- unexplored combinations
- weak evaluation

## Dataset Agent

Checks:
- source
- license
- provenance
- size
- schema
- labels
- temporal structure
- train/test suitability
- leakage risk

## EDA Agent

Runs:
- schema analysis
- missingness
- duplicates
- outliers
- distributions
- correlations
- temporal trends
- anomaly checks
- leakage checks

## Experiment Agent

Creates:
- hypothesis
- baselines
- proposed method
- metrics
- split strategy
- ablations
- sensitivity analysis
- statistical tests

## NLP Agent

Supports:
- scientific text classification
- information extraction
- embeddings
- claim extraction
- citation intent
- semantic similarity

## Time-Series Agent

Supports:
- temporal EDA
- lag analysis
- autocorrelation
- forecasting
- anomaly detection
- sequence modelling

## ML / NN Agent

Runs:
- classical ML baselines
- deep-learning experiments
- hyperparameter search
- explainability

## RL Agent

Use RL where sequential decision-making exists.

Research direction:
**RL-based experiment/workflow selection.**

Possible actions:
- search
- inspect
- retrieve
- run baseline
- run ablation
- change feature
- reproduce
- run statistical test
- stop

Reward:
- useful information gain
- valid experiment
- statistically supported result
- reproducibility

Penalties:
- redundant searches
- invalid experiments
- leakage
- unsupported claims

## Statistics Agent

Calculates:
- confidence intervals
- effect size
- paired tests
- bootstrap
- multiple-comparison correction where appropriate

## Evidence Agent

Maps:
```text
Claim → Source → Exact Evidence → Confidence
```

## Reviewer Agent

Checks:
- novelty
- methodology
- dataset
- statistics
- citations
- claims
- limitations

## Reproducibility Agent

Checks:
- dataset availability
- code availability
- dependency environment
- execution
- reported vs reproduced metrics

---

# 9. End-to-End Workflow

```text
Research Question
        ↓
Scope + terminology
        ↓
Literature search
        ↓
Paper parsing
        ↓
NLP extraction
        ↓
Knowledge Graph
        ↓
Gap / contradiction detection
        ↓
Hypothesis
        ↓
Dataset discovery
        ↓
Dataset validation
        ↓
EDA
        ↓
Experiment design
        ↓
Baseline
        ↓
Proposed model
        ↓
Ablations
        ↓
Statistics
        ↓
Verification
        ↓
Reproduction
        ↓
Reviewer critique
        ↓
Final finding
        ↓
Research report
```

---

# 10. MongoDB Data Model

## `research_projects`

Fields:
- project_id
- question
- domain
- objectives
- hypotheses
- status
- created_at
- updated_at

## `papers`

Fields:
- paper_id
- title
- authors
- year
- DOI
- source
- abstract
- text_reference
- embedding
- extraction_status

## `paper_extractions`

Fields:
- paper_id
- methods
- datasets
- metrics
- findings
- limitations
- future_work
- claims
- confidence

## `datasets`

Fields:
- dataset_id
- name
- source
- license
- reference
- size
- schema
- task
- temporal
- train_test
- quality_score

## `experiments`

Fields:
- experiment_id
- project_id
- hypothesis
- model
- dataset
- configuration
- seed
- metrics
- artifact_paths
- status

## `agent_runs`

Fields:
- run_id
- project_id
- agent
- action
- input
- output
- tool
- timestamp
- latency
- token/cost metadata
- confidence

## `evidence`

Fields:
- claim_id
- claim
- source
- evidence_span
- support_score
- verification_status

## `reproductions`

Fields:
- paper_id
- environment
- reported_metrics
- reproduced_metrics
- difference
- status
- notes

---

# 11. Neo4j Knowledge Graph

## Nodes

```text
Paper
Author
Method
Dataset
Metric
Task
Finding
Limitation
Claim
Experiment
Institution
ResearchArea
```

## Relationships

```text
AUTHORED_BY
PROPOSES
USES_DATASET
EVALUATES_ON
REPORTS_METRIC
HAS_FINDING
HAS_LIMITATION
CITES
EXTENDS
CONTRADICTS
SUPPORTS
REPRODUCES
TESTS
BELONGS_TO
```

## Example

```text
Paper A
 ├── PROPOSES → PPO
 ├── USES_DATASET → C-MAPSS
 ├── REPORTS_METRIC → Maintenance Cost
 └── HAS_LIMITATION → No cross-domain evaluation

Paper B
 ├── PROPOSES → QR-DQN
 └── USES_DATASET → FEMTO
```

The graph should make questions such as this queryable:

> Which methods and datasets exist separately, but have not yet been tested together?

---

# 12. RAG / Evidence Layer

RAG should not merely answer questions from PDFs.

It should support:

- literature retrieval
- exact evidence retrieval
- claim verification
- method comparison
- dataset discovery
- historical research context

Every important generated claim should ideally contain:

```text
Claim
 ↓
Source
 ↓
Evidence span
 ↓
Confidence
 ↓
Verification state
```

---

# 13. Subject Coverage

| Subject | Implementation |
|---|---|
| Reinforcement Learning | Research workflow optimization + domain experiments |
| NLP | Paper/claim/citation extraction and scientific text experiments |
| Time Series | Forecasting, anomaly detection and prognostics experiments |
| ML | Classical baselines and research comparisons |
| Neural Networks | LSTM/GRU/Transformer/GNN experiments |
| EDA | Automated dataset investigation |
| Data Analytics/Data Science | Statistics, comparisons, dashboards, experiment analysis |

Do not artificially force all seven into every research question.

---

# 14. ML / NN Modules

## Classical ML

- Logistic Regression
- Random Forest
- XGBoost
- LightGBM
- SVM

## Neural Networks

- MLP
- CNN when appropriate
- LSTM
- GRU
- Transformer
- GNN

## NLP

Start with:
- TF-IDF
- sentence embeddings

Then:
- Transformer
- LLM-based extraction

## Time Series

Start with:
- rolling statistics
- ARIMA/statistical baseline
- XGBoost features

Then:
- LSTM/GRU
- Temporal Transformer

## RL

Start with:
- Q-learning
- DQN
- PPO

Then:
- risk-aware/constrained RL
- workflow optimization

---

# 15. First Research Demonstration

Recommended first question:

**Does uncertainty-aware reinforcement learning improve predictive-maintenance decisions under cross-domain distribution shift?**

Pipeline:

```text
Literature
 ↓
Research Gap
 ↓
Hypothesis
 ↓
C-MAPSS / FEMTO / public prognostics datasets
 ↓
EDA
 ↓
RUL Neural Model
 ↓
RL Maintenance Policy
 ↓
Uncertainty Estimation
 ↓
Cross-Domain Evaluation
 ↓
Verification
```

This single demonstration exercises:
- NLP
- RAG
- Knowledge Graph
- EDA
- Data Analytics
- ML
- NN
- Time Series
- RL
- Agents

---

# 16. Benchmark / Ablation Study

Compare:

### A
LLM-only research agent

### B
LLM + RAG

### C
LLM + RAG + Knowledge Graph

### D
LLM + RAG + KG + tools

### E
D + verification

### F
E + RL workflow optimization

Measure whether each layer actually improves the system.

---

# 17. Research Evaluation

## Research discovery

- gap precision
- gap relevance
- hypothesis quality
- literature coverage

## Evidence

- citation correctness
- evidence entailment
- unsupported-claim rate

## Experiment

- task performance
- confidence interval
- statistical significance
- effect size
- robustness

## Agent

- task success
- redundant actions
- tool efficiency
- latency
- cost

## Reproducibility

- reproduction success
- metric deviation

## Reliability

- hallucination rate
- invalid-experiment rate
- leakage detection rate
- false-verification rate

---

# 18. Strong Research Contribution

Do **not** claim:

> "First academic research agent."

Instead investigate:

> **Can a verification-centered architecture make autonomous data-driven research more reliable than simpler LLM research agents?**

Potential contributions:

1. Evidence/claim graph
2. Verification protocol
3. Reproducibility protocol
4. RL-based experiment selection
5. Benchmark
6. Ablation study
7. Confidence calibration

---

# 19. Strong Novel Research Directions

## A. Verification-aware research agent
Agent checks its own scientific claims.

## B. Reproducibility-aware planning
Agent prefers experiments that can actually be reproduced.

## C. RL-based experiment selection
Agent learns which experiment to run next.

## D. Research contradiction mining
Find conflicting findings rather than only consensus.

## E. Temporal research knowledge graph
Track how methods and findings evolve over time.

## F. Evidence graph
Every final claim is connected to supporting evidence.

## G. Research confidence calibration
Compare stated confidence against actual correctness.

## H. Cross-domain research transfer
Study whether research strategies transfer across NLP, ML, time series and RL.

---

# 20. Human-in-the-Loop Gates

Require approval before:
- expensive experiments
- arbitrary external code execution
- final hypothesis selection
- publication-ready claims

Allow automation for:
- paper parsing
- EDA
- baseline generation
- statistical checks
- evidence mapping

---

# 21. API Design

```text
POST /research
GET  /research/{id}

POST /research/{id}/plan
POST /research/{id}/literature/search
POST /research/{id}/literature/extract
POST /research/{id}/gap
POST /research/{id}/hypothesis

POST /research/{id}/datasets/search
POST /research/{id}/eda

POST /research/{id}/experiments
GET  /research/{id}/experiments

POST /research/{id}/verify
POST /research/{id}/reproduce
POST /research/{id}/report

GET /research/{id}/graph
GET /agents/runs/{id}
GET /health
```

---

# 22. Agent State Machine

```text
CREATED
 ↓
PLANNING
 ↓
LITERATURE
 ↓
GAP_ANALYSIS
 ↓
HYPOTHESIS
 ↓
DATASET
 ↓
EDA
 ↓
EXPERIMENT_PLANNING
 ↓
RUNNING
 ↓
STATISTICS
 ↓
VERIFICATION
 ↓
REPRODUCTION
 ↓
REVIEW
 ↓
REPORT
 ↓
HUMAN_APPROVAL
 ↓
COMPLETED
```

Support rollback to an earlier state.

---

# 23. Repository Layout

```text
academic-research-agent/
├── frontend/
├── backend/
├── notebooks/
│   ├── eda/
│   ├── nlp/
│   ├── ml/
│   ├── nn/
│   ├── timeseries/
│   └── rl/
├── datasets/
├── experiments/
├── models/
├── papers/
├── artifacts/
├── docs/
├── docker/
├── scripts/
├── tests/
├── .env.example
├── docker-compose.yml
└── README.md
```

---

# 24. Environment Configuration

```text
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GOOGLE_API_KEY=

MONGODB_URI=

NEO4J_URI=
NEO4J_USERNAME=
NEO4J_PASSWORD=

VECTOR_DB_URI=

SEMANTIC_SCHOLAR_API_KEY=
CROSSREF_EMAIL=
```

Never commit API keys.

Use `.env` locally and deployment secrets in production.

---

# 25. Databricks / Colab / Jupyter Strategy

## Databricks Free Edition

Use for:
- ingestion
- SQL
- ETL
- feature engineering
- analytics
- preprocessing

## Google Colab

Use for:
- GPU-heavy NN training
- Transformer training
- RL

## Jupyter

Use for:
- EDA
- experiment development
- reproducibility
- research notebooks

## FastAPI

Use for:
- orchestration
- job submission
- status
- inference
- results

Do not use FastAPI as the training environment.

---

# 26. V1 Build Scope

Build only:

```text
Question
 ↓
Literature Search
 ↓
Paper Extraction
 ↓
Neo4j Knowledge Graph
 ↓
Gap Detection
 ↓
Dataset Selection
 ↓
EDA
 ↓
Baseline Experiment
 ↓
Verification
 ↓
Report
```

Then expand with:
- NLP experiment
- time-series experiment
- ML/NN experiment
- RL
- reproduction
- RL workflow optimizer

---

# 27. Development Roadmap

## Stage 1 — Foundation
React + FastAPI + MongoDB + Neo4j + project creation.

## Stage 2 — Literature
Search + ingestion + extraction + KG.

## Stage 3 — Research Gap
Paper matrix + contradictions + gap generation.

## Stage 4 — Dataset / EDA
Dataset registry + automated EDA + quality checks.

## Stage 5 — Experiment Engine
ML + NN + NLP + time series + RL.

## Stage 6 — Verification
Evidence checking + statistics + leakage detection.

## Stage 7 — Reproduction
Environment capture + reproduction + comparison.

## Stage 8 — Research Workflow RL
RL-based experiment/action selection.

## Stage 9 — Dashboard
Complete research command center.

## Stage 10 — Paper
Controlled benchmark + ablations + statistical analysis.

---

# 28. Definition of Done

A completed research run must contain:

- research question
- scope
- literature sources
- extracted scientific claims
- evidence links
- research gap
- falsifiable hypothesis
- dataset provenance
- license information
- EDA
- leakage checks
- baseline
- proposed experiment
- metrics
- statistical validation
- ablations
- reproducibility status
- reviewer critique
- supported vs speculative conclusions

---

# 29. Instructions for Antigravity / Claude

Treat this document as the system specification.

Build incrementally.

Do not scaffold every feature before validating the previous stage.

Keep:
- frontend
- backend
- agents
- database adapters
- ML code
- notebooks
- experiments
- verification

modular.

Every experiment must have:
- experiment ID
- dataset version
- model version
- configuration
- random seed
- metrics
- artifacts
- timestamp

Every important research claim should have provenance.

Do not let the LLM silently invent experimental results.

Never claim a hypothesis is scientifically proven merely because the LLM generated it.

The UI should expose:
- what the agent is doing
- what evidence it used
- what tools were called
- what experiments ran
- what failed
- what was verified
- confidence
- provenance

Start with V1 before adding advanced autonomy.

---

# 30. Suggested Product Name

Primary:
**ARIA — Academic Research Intelligence & Analysis**

Alternative:
- RESEARCHER
- VERITAS
- SCIENTIA
- RESEARCHOS
- AURORA Research Agent

Recommended internal architecture naming:
**ARIA Core + Research Manager + Specialist Agents + Verification Engine + Experiment Engine.**
