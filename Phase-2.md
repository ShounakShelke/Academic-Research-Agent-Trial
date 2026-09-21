# Backend + Frontend Integration Plan

Since the **frontend is already completed**, do not redesign or rename anything. The next phase should turn the existing UI into a functional application.

The target architecture should be:

```text
                    ┌──────────────────────┐
                    │   React + TypeScript  │
                    │   Existing Frontend   │
                    └──────────┬───────────┘
                               │ REST API
                               ▼
                    ┌──────────────────────┐
                    │       FastAPI        │
                    │   Backend / Services  │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
       ┌────────────┐   ┌─────────────┐   ┌──────────────┐
       │ PostgreSQL │   │   Neo4j     │   │ File Storage │
       │ Main DB    │   │ Research KG │   │ Papers/Data  │
       └────────────┘   └─────────────┘   └──────────────┘
              │
              ▼
       ┌────────────────────────────┐
       │ Research / Agent Services  │
       │ Literature / EDA / ML / RL │
       │ Evidence / Verification    │
       └────────────────────────────┘
```

For the **first working version**, use:

* **FastAPI** → backend
* **PostgreSQL/Supabase** → primary database
* **Neo4j** → knowledge graph
* **React frontend** → existing UI
* **SQLAlchemy + Alembic** → database layer
* **Pydantic** → API schemas
* **WebSocket/SSE later** → live agent execution
* realistic seeded research data → immediately make every screen functional

---

# Phase 1 — Backend Foundation

Create:

```text
backend/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   ├── agents/
│   ├── graph/
│   ├── research/
│   ├── experiments/
│   ├── verification/
│   └── utils/
│
├── migrations/
├── seed/
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

Backend should start with:

```text
GET /health
```

Response:

```json
{
  "status": "healthy",
  "database": "connected",
  "version": "1.0.0"
}
```

---

# Phase 2 — PostgreSQL Database

Use PostgreSQL as the primary application database.

## Main tables

### users

```text
id
name
email
avatar
role
created_at
updated_at
```

### research_projects

```text
id
title
description
research_question
status
progress
domain
created_by
created_at
updated_at
```

Example:

```text
PRJ-001
"Uncertainty-Aware Reinforcement Learning
for Predictive Maintenance"

domain:
Machine Learning / Reinforcement Learning

status:
RUNNING
```

---

### research_questions

```text
id
project_id
question
type
status
created_at
```

---

### papers

```text
id
title
abstract
authors
year
venue
doi
url
citation_count
open_access
status
created_at
```

---

### paper_extractions

```text
id
paper_id
problem
method
dataset
metrics
findings
limitations
future_work
confidence
created_at
```

---

### datasets

```text
id
name
description
domain
source
url
license
rows
columns
time_start
time_end
status
created_at
```

---

### dataset_columns

```text
id
dataset_id
column_name
dtype
description
missing_percentage
unique_values
```

---

### experiments

```text
id
project_id
name
model
dataset
version
status
started_at
completed_at
reward
accuracy
precision
recall
f1
rmse
mae
created_at
```

---

### experiment_runs

```text
id
experiment_id
run_number
parameters
metrics
seed
git_commit
environment
status
created_at
```

---

### research_gaps

```text
id
project_id
title
description
evidence_count
confidence
status
created_at
```

---

### hypotheses

```text
id
project_id
statement
type
variables
expected_result
status
created_at
```

---

### claims

```text
id
project_id
claim
claim_type
confidence
verification_status
created_at
```

---

### evidence

```text
id
claim_id
source_type
source_id
text
location
confidence
verification_status
created_at
```

---

### agent_runs

```text
id
project_id
agent_name
task
status
input
output
runtime_ms
confidence
started_at
completed_at
```

---

### verification_results

```text
id
claim_id
verification_type
result
confidence
details
created_at
```

---

### reproducibility_records

```text
id
experiment_id
dataset_version
git_commit
python_version
dependencies
random_seed
configuration
status
created_at
```

---

# Phase 3 — Neo4j Knowledge Graph

Keep Neo4j separate from PostgreSQL.

PostgreSQL answers:

> "What is the application's stored data?"

Neo4j answers:

> "How are these research entities related?"

Create nodes:

```text
Paper
Author
Method
Dataset
Task
Metric
Finding
Limitation
Claim
Experiment
Institution
ResearchArea
ResearchGap
Hypothesis
```

Relationships:

```text
AUTHORED_BY
CITES
USES_DATASET
USES_METHOD
EVALUATES
REPORTS_METRIC
HAS_FINDING
HAS_LIMITATION
SUPPORTS
CONTRADICTS
EXTENDS
REPRODUCES
TESTS
BELONGS_TO
ADDRESSES
GENERATES
```

Example:

```text
Paper
   │
   ├──USES_METHOD──> SAC
   │
   ├──USES_DATASET─> C-MAPSS
   │
   ├──REPORTS──────> RMSE
   │
   ├──HAS_FINDING──> Improved robustness
   │
   └──HAS_LIMITATION──> Distribution shift
```

The uploaded reference uses graph relationships, architecture diagrams and graph-oriented conceptual flows; retain that visual/structural philosophy while making the actual application interactive. 

---

# Phase 4 — Seed Realistic Research Data

Do **not** leave the frontend with generic placeholder cards.

Create a proper research dataset.

Start with one complete research project:

## Project

```text
Uncertainty-Aware Reinforcement Learning
for Predictive Maintenance
```

Research question:

```text
Can uncertainty-aware reinforcement learning
reduce maintenance cost and failure risk under
cross-domain distribution shift?
```

---

## Papers

Seed approximately:

```text
20–30 papers
```

Each with:

* title
* authors
* year
* abstract
* methods
* datasets
* metrics
* findings
* limitations
* DOI/URL where available

Do not fabricate real citations.

For initially seeded demonstration data, clearly mark records as:

```text
DEMO DATA
```

until actual paper APIs are connected.

---

# Phase 5 — Dataset Library

Create realistic datasets:

### Dataset 1

```text
NASA C-MAPSS
```

Domain:

Predictive Maintenance

Type:

Multivariate Time Series

---

### Dataset 2

```text
NASA IMS Bearing Dataset
```

Domain:

Condition Monitoring

---

### Dataset 3

```text
CWRU Bearing Dataset
```

Domain:

Fault Diagnosis

---

### Dataset 4

```text
Engine Predictive Maintenance Dataset
```

Domain:

Vehicle / Engine Health

---

Each dataset should have:

```text
dataset overview
schema
statistics
sample rows
time range
missing values
feature descriptions
data quality
license/source
```

---

# Phase 6 — Make EDA Actually Work

When user clicks:

```text
EDA
```

the frontend calls:

```http
POST /eda
```

Backend loads dataset and calculates:

```text
row count
column count
missing values
duplicates
mean
median
std
min
max
quartiles
outliers
correlations
class distribution
time-series statistics
```

Return:

```json
{
  "rows": 19500,
  "columns": 8,
  "missing_values": {},
  "duplicate_rows": 4,
  "numeric_summary": {},
  "correlations": {},
  "outliers": {},
  "time_series": {}
}
```

Then the existing frontend charts consume actual API data.

---

# Phase 7 — Make Experiments Functional

Create a basic experiment engine.

Initially support:

### ML

```text
Logistic Regression
Random Forest
XGBoost
SVM
```

### Neural Networks

```text
MLP
LSTM
GRU
```

### Time Series

```text
ARIMA
LSTM
GRU
Transformer baseline
```

### RL

```text
Q-Learning
DQN
PPO
SAC
```

Do not pretend these are production training runs.

Create actual executable experiment services.

For expensive models, use:

```text
queued → running → completed
```

and persist the results.

---

# Phase 8 — Research Agent Backend

Implement agents as services.

```text
ResearchManager
        │
        ├── LiteratureAgent
        ├── PaperExtractionAgent
        ├── DatasetAgent
        ├── EDAAgent
        ├── ExperimentAgent
        ├── NLPAgent
        ├── TimeSeriesAgent
        ├── MLAgent
        ├── NNAgent
        ├── RLAgent
        ├── StatisticsAgent
        ├── EvidenceAgent
        ├── VerificationAgent
        └── ReproducibilityAgent
```

For now, these can operate on deterministic backend workflows.

Later they can receive LLM APIs.

---

# Phase 9 — Research Workflow

When user creates:

```text
New Research
```

the backend should execute:

```text
CREATE PROJECT
       ↓
RESEARCH QUESTION
       ↓
LITERATURE
       ↓
PAPER EXTRACTION
       ↓
RESEARCH GAP
       ↓
HYPOTHESIS
       ↓
DATASET
       ↓
EDA
       ↓
EXPERIMENT
       ↓
STATISTICS
       ↓
EVIDENCE
       ↓
VERIFICATION
       ↓
REPRODUCIBILITY
       ↓
REPORT
```

Persist every stage.

---

# Phase 10 — Make Chat Actually Functional

The terminal chatbot should no longer use static mock responses.

Example:

User:

```text
$ find research gaps in predictive maintenance RL
```

Frontend:

```http
POST /chat
```

Backend:

```text
ResearchManager
       ↓
Literature service
       ↓
PostgreSQL
       ↓
Neo4j
       ↓
Evidence service
       ↓
Response
```

Return structured information:

```json
{
  "message": "...",
  "actions": [
    {
      "type": "literature.search",
      "status": "completed"
    },
    {
      "type": "gap.detect",
      "status": "completed"
    }
  ],
  "sources": [],
  "claims": [],
  "graph_updates": []
}
```

The frontend renders these as the terminal execution log.

---

# Phase 11 — Knowledge Graph Must Be Live

When a paper is added:

```text
Paper
   ↓
Extraction
   ↓
Methods
Datasets
Authors
Metrics
Findings
Limitations
   ↓
Neo4j
```

Then the Knowledge Graph automatically updates.

When the user clicks:

```text
Add to Graph
```

call:

```http
POST /graph/papers/{paper_id}
```

Then refresh graph data:

```http
GET /graph
```

The graph page should display actual database nodes instead of hardcoded nodes.

---

# Phase 12 — Evidence System

Create:

```http
GET /claims
GET /claims/{id}
GET /claims/{id}/evidence
POST /claims/{id}/verify
```

A claim should be connected to evidence.

Example:

```text
CLAIM
   │
   ├── SUPPORTED BY → Paper A
   │
   ├── SUPPORTED BY → Experiment 12
   │
   └── CONTRADICTED BY → Paper B
```

This should also appear in Neo4j.

---

# Phase 13 — Verification

Implement real checks.

### Citation verification

Check:

```text
source exists
title matches
authors match
year matches
DOI/URL exists
```

### Dataset verification

Check:

```text
source
license
schema
missingness
duplicates
```

### Experiment verification

Check:

```text
seed
dataset version
parameters
metrics
environment
```

### Statistical verification

Support:

```text
t-test
Mann-Whitney U
Wilcoxon
confidence intervals
effect size
```

---

# Phase 14 — Reproducibility

Every experiment should generate:

```text
EXP-0001
```

with:

```text
dataset version
model
parameters
random seed
Python version
package versions
timestamp
Git commit
metrics
artifact location
```

Frontend should show:

```text
✓ Dataset locked
✓ Seed recorded
✓ Configuration saved
✓ Metrics stored
✓ Environment recorded
```

---

# Phase 15 — Report Generator

Implement:

```http
POST /report
```

Generate:

```text
Abstract
Research Question
Literature Review
Research Gap
Hypothesis
Dataset
Methodology
EDA
Experiments
Results
Statistical Analysis
Limitations
Conclusion
References
```

Initially generate Markdown/HTML.

PDF/DOCX export can come later.

---

# Phase 16 — Frontend API Integration

Create:

```text
frontend/src/services/api/

researchApi.ts
literatureApi.ts
datasetApi.ts
edaApi.ts
experimentApi.ts
agentApi.ts
graphApi.ts
evidenceApi.ts
verificationApi.ts
reportApi.ts
```

Central API client:

```text
apiClient.ts
```

Environment:

```env
VITE_API_URL=http://localhost:8000/api
```

Replace every hardcoded frontend dataset with API calls.

Use:

```text
TanStack Query
```

for:

* caching
* loading
* error states
* refetching
* mutations

---

# Phase 17 — Loading / Error / Empty States

Every screen needs real states:

```text
Loading...
```

```text
No experiments yet
```

```text
Unable to connect to backend
```

```text
Database unavailable
```

```text
Experiment running...
```

Do not leave broken blank screens.

---

# Phase 18 — Authentication

Do not make authentication the first blocker.

First make:

```text
single-user development mode
```

fully functional.

Then add:

```text
Supabase Auth
```

or JWT authentication.

---

# Phase 19 — API Structure

Final API:

```text
/api

GET    /health

/research
POST   /
GET    /
GET    /{id}
PUT    /{id}
DELETE /{id}
POST   /{id}/plan

/literature
GET    /search
POST   /extract

/datasets
GET    /
GET    /{id}
GET    /{id}/schema
GET    /{id}/preview

/eda
POST   /

/experiments
POST   /
GET    /
GET    /{id}
POST   /{id}/run

/agents
GET    /
POST   /run
GET    /runs/{id}

/graph
GET    /
GET    /node/{id}
GET    /node/{id}/neighbors
POST   /papers/{id}
POST   /sync

/claims
GET    /
GET    /{id}
GET    /{id}/evidence

/verification
POST   /
GET    /{id}

/reproducibility
GET    /{experiment_id}
POST   /{experiment_id}/check

/report
POST   /
GET    /{project_id}

/chat
POST   /
GET    /sessions
GET    /sessions/{id}
```

---

# Phase 20 — Build Order

Do **not** try to implement everything simultaneously.

### STEP 1

Backend skeleton

```text
FastAPI
PostgreSQL
SQLAlchemy
Alembic
```

### STEP 2

Database models + migrations

### STEP 3

Seed realistic research data

### STEP 4

Connect:

```text
Dashboard
Projects
Papers
Datasets
```

### STEP 5

Connect:

```text
EDA
Experiments
```

### STEP 6

Connect:

```text
Neo4j
Knowledge Graph
```

### STEP 7

Connect:

```text
Agents
Research Workflow
```

### STEP 8

Connect:

```text
Terminal Chat
```

### STEP 9

Evidence + Verification

### STEP 10

Reproducibility

### STEP 11

Report generation

### STEP 12

Real external APIs / LLMs

---

# Final Working Version

The finished application should allow this complete flow:

```text
USER
 │
 ▼
"Investigate uncertainty-aware RL
for predictive maintenance"
 │
 ▼
CREATE RESEARCH PROJECT
 │
 ▼
LITERATURE SEARCH
 │
 ▼
PAPER EXTRACTION
 │
 ▼
KNOWLEDGE GRAPH
 │
 ├── Papers
 ├── Authors
 ├── Methods
 ├── Datasets
 ├── Findings
 └── Limitations
 │
 ▼
RESEARCH GAP
 │
 ▼
HYPOTHESIS
 │
 ▼
DATASET
 │
 ▼
EDA
 │
 ▼
BASELINE
 │
 ▼
RL EXPERIMENT
 │
 ▼
STATISTICAL ANALYSIS
 │
 ▼
EVIDENCE
 │
 ▼
VERIFICATION
 │
 ▼
REPRODUCIBILITY
 │
 ▼
RESEARCH REPORT
```

The important change is that **every visible frontend element should now have a real data source**. The dashboard, projects, papers, datasets, EDA, experiments, agents, evidence and Knowledge Graph should all be driven from the database rather than static frontend mock objects.

### Recommended first milestone

Get this exact slice working end-to-end first:

```text
React
  ↓
FastAPI
  ↓
PostgreSQL
  ↓
Research Project
  ↓
Dataset
  ↓
EDA
  ↓
Experiment
  ↓
Results
  ↓
React dashboard
```

Then add Neo4j and the agent layer. This gives you a functioning research application early instead of spending weeks building infrastructure before anything works.
