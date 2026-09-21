# Phase 3 — Testing, Validation & Production Hardening

Since Phase 2 is currently **architecture/planning complete** and you want to test before moving further, I would make Phase 3 specifically about **testing the entire Academic Research Agent without adding major new features**.

Give the following prompt directly to Antigravity:

```txt
PHASE 3 — ACADEMIC RESEARCH AGENT
TESTING, VALIDATION, DEBUGGING & PRODUCTION HARDENING

Project Name:
Academic Research Agent

IMPORTANT:
Phase 1 frontend design is complete.
Phase 2 architecture and implementation plan are complete.
Do NOT redesign the frontend during Phase 3.

Phase 3 is focused on:
- testing
- integration validation
- debugging
- data validation
- API validation
- database validation
- frontend/backend validation
- experiment correctness
- Knowledge Graph correctness
- security checks
- performance checks
- error handling
- documentation of known issues

Do NOT start major new features unless required to fix a broken Phase 2 feature.

==================================================
1. FIRST — INSPECT THE CURRENT IMPLEMENTATION
==================================================

Before changing anything:

1. Inspect the entire repository.
2. Inspect:
   - frontend/
   - backend/
   - database configuration
   - Alembic migrations
   - seed scripts
   - API routers
   - services
   - agents
   - experiment engine
   - EDA engine
   - Knowledge Graph implementation
   - chat/event streaming implementation
   - frontend API/service layer
   - environment configuration
   - package/dependency files
   - existing tests
   - implementation_plan.md
3. Identify which Phase 2 components are:
   - implemented
   - partially implemented
   - placeholder
   - mocked
   - broken
   - not implemented
4. Create:

PHASE3_STATUS.md

with:

- Component
- Expected behavior
- Current state
- Test status
- Known issue
- Severity
- Required fix

Do not assume that something is implemented simply because it appears in the plan.

==================================================
2. DEFINE THE TESTING STRATEGY
==================================================

Create a complete testing structure:

backend/tests/
frontend/tests/ or the project's existing test structure

Use appropriate tools such as:

Backend:
- pytest
- pytest-asyncio
- httpx/TestClient
- SQLAlchemy test database
- temporary SQLite where appropriate
- PostgreSQL integration tests where required

Frontend:
- Vitest
- React Testing Library
- existing project testing stack if already configured

Integration:
- FastAPI + PostgreSQL/SQLite
- FastAPI + Neo4j/NetworkX
- frontend + backend

Do not add unnecessary testing frameworks if the repository already has an appropriate setup.

==================================================
3. BACKEND HEALTH TESTS
==================================================

Test:

GET /health

Verify:

- HTTP 200
- valid JSON
- backend status
- database status
- graph status where applicable

Also test:

- application startup
- application shutdown
- invalid environment variables
- missing optional API keys
- database connection failure
- graph database connection failure

The application should fail clearly and safely.

==================================================
4. DATABASE TESTING
==================================================

Test all SQLAlchemy models.

Verify:

- table creation
- migrations
- foreign keys
- unique constraints
- nullable/non-nullable fields
- indexes
- relationships
- cascade behavior
- timestamps
- enum/status validation

Test:

Users
Research Projects
Research Questions
Papers
Paper Authors
Paper Extractions
Datasets
Dataset Columns
Research Gaps
Hypotheses
Experiments
Experiment Runs
Claims
Evidence
Verification Results
Agent Runs
Reproducibility Records
Research Sessions
Chat Messages
Notifications
Reports

Verify there are no orphaned records.

Test transaction rollback.

Example:

If creation of a project and associated records fails halfway through,
the database must not remain partially corrupted.

==================================================
5. MIGRATION TESTING
==================================================

Run:

alembic upgrade head

against a clean database.

Then verify:

- all tables exist
- all constraints exist
- indexes exist
- relationships work

Test:

alembic downgrade

where practical.

Then recreate the database from migrations.

The database must be reproducible from migration files alone.

==================================================
6. SEED DATA TESTING
==================================================

Run the seed process on a clean database.

Verify the seeded dataset contains the intended realistic research data.

Expected minimum:

- 3 research projects
- 25+ papers
- 8+ datasets
- 20+ experiments
- 50+ claims/evidence records
- 15+ agent runs
- 100+ Knowledge Graph relationships/entities where applicable

Primary research project:

"Uncertainty-Aware Reinforcement Learning for Predictive Maintenance"

Verify its relationships between:

Research Project
→ Research Question
→ Papers
→ Datasets
→ Research Gaps
→ Hypotheses
→ Experiments
→ Claims
→ Evidence
→ Verification
→ Reproducibility

Seed must be IDEMPOTENT.

Running:

python seed/seed_database.py

twice must not create duplicate records.

Do not create fake-looking random data that is presented as real research.

Clearly label demonstration/seed data where appropriate.

==================================================
7. API TESTING
==================================================

Test every implemented API route.

For each endpoint verify:

- valid request
- valid response
- invalid request
- missing required fields
- invalid IDs
- nonexistent resources
- malformed input
- database failure
- correct HTTP status code
- correct response schema

Expected groups:

/api/projects
/api/research
/api/papers
/api/literature
/api/datasets
/api/eda
/api/experiments
/api/graph
/api/agents
/api/chat
/api/claims
/api/evidence
/api/verification
/api/reproducibility
/api/reports
/api/notifications

Do not mark an endpoint as passing merely because it returns HTTP 200.

Verify that the returned data is actually correct.

==================================================
8. RESEARCH PROJECT TESTING
==================================================

Test:

Create project
Read project
Update project
Delete/archive project
List projects

Verify:

- project status transitions
- progress values
- timestamps
- associated records
- invalid status transitions
- nonexistent project handling

Test realistic workflow:

CREATE
→ PLANNING
→ LITERATURE
→ GAP_ANALYSIS
→ HYPOTHESIS
→ DATASET
→ EDA
→ EXPERIMENT_PLANNING
→ RUNNING
→ STATISTICS
→ VERIFICATION
→ REPRODUCTION
→ REVIEW
→ REPORT
→ COMPLETED

Do not allow invalid transitions unless explicitly supported.

==================================================
9. PAPER & LITERATURE TESTING
==================================================

Test:

- paper creation
- paper retrieval
- paper search
- paper metadata
- author relationships
- extraction
- citation relationships
- graph synchronization

Verify that duplicate papers are handled correctly.

Potential duplicate keys:

- DOI
- external paper ID
- canonical URL

Do not invent citations.

If external literature APIs are unavailable:

- return a clear unavailable state
- do not fabricate papers
- do not fabricate metadata

==================================================
10. PAPER EXTRACTION TESTING
==================================================

Test extraction of:

- title
- authors
- abstract
- methods
- datasets
- metrics
- findings
- limitations
- claims

Verify that extraction failures are represented explicitly.

Do not convert missing information into invented information.

==================================================
11. DATASET TESTING
==================================================

Test dataset registration and loading.

For supported datasets verify:

- source
- version
- format
- dimensions
- columns
- datatypes
- missing values
- target column
- time column if applicable
- provenance

Important benchmark datasets may include:

- NASA C-MAPSS
- NASA IMS Bearing
- CWRU Bearing Dataset
- other configured public datasets

Do not silently claim that a dataset was downloaded or processed if it was not.

If external download is unavailable, return a clear source/download status.

==================================================
12. EDA ENGINE TESTING
==================================================

EDA must perform real computation.

Test:

- row count
- column count
- datatypes
- missing values
- duplicate rows
- descriptive statistics
- categorical distributions
- correlations
- outliers
- class distribution
- time-series characteristics
- data quality
- leakage warnings

Use controlled test datasets where expected outputs are known.

Example:

Create a small dataframe with:

10 rows
2 numeric columns
1 categorical column
known missing values
known duplicate
known outlier

Verify that the EDA engine returns exactly the expected values.

Do not hardcode results.

==================================================
13. EXPERIMENT ENGINE TESTING
==================================================

This is a CRITICAL component.

Experiments must execute actual algorithms.

Test at minimum:

CLASSICAL ML:
- Logistic Regression
- Random Forest
- SVM
- XGBoost if configured

NEURAL NETWORK:
- MLP
- LSTM
- GRU

TIME SERIES:
- ARIMA
- LSTM/GRU where configured

REINFORCEMENT LEARNING:
- Q-Learning
- DQN
- PPO
- SAC where implemented

Use SMALL deterministic test datasets/environments for automated tests.

Do not use extremely long training runs inside normal unit tests.

Verify:

- model initialization
- training
- prediction
- metrics
- runtime
- parameters
- random seed
- artifact/result persistence
- experiment status

Statuses should behave correctly:

PENDING
→ RUNNING
→ COMPLETED

or

PENDING
→ RUNNING
→ FAILED

A failed experiment must not be marked COMPLETED.

==================================================
14. EXPERIMENT METRIC VALIDATION
==================================================

Verify that metrics are mathematically correct.

Classification:

- Accuracy
- Precision
- Recall
- F1
- ROC-AUC

Regression:

- MAE
- MSE
- RMSE
- R²

Time Series:

- MAE
- RMSE
- MAPE

RL:

- reward
- episode length
- success rate
- failure cost
- maintenance cost
- risk

Use known prediction/ground-truth arrays and independently calculate expected values.

Compare engine output against expected values.

Do not fabricate metric values.

==================================================
15. STATISTICS ENGINE TESTING
==================================================

Test:

- Welch t-test
- Mann-Whitney U
- Wilcoxon
- confidence intervals
- effect size

Use known synthetic datasets.

Verify:

- statistic
- p-value
- confidence interval
- effect size
- sample sizes

Also test:

- insufficient sample sizes
- constant arrays
- NaN values
- invalid inputs

==================================================
16. KNOWLEDGE GRAPH TESTING
==================================================

Test both:

Neo4j implementation
AND
NetworkX fallback if implemented.

Verify node types:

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
ResearchArea
Institution
ResearchGap
Hypothesis

Verify relationships:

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

Test:

- node creation
- edge creation
- search
- node retrieval
- neighbors
- shortest path
- path traversal
- filtering
- graph statistics
- synchronization
- duplicate prevention

Verify graph counts against expected seeded data.

==================================================
17. GRAPH CONSISTENCY TESTING
==================================================

Create a test research project and verify:

Project
→ Paper
→ Author
→ Method
→ Dataset
→ Experiment
→ Claim
→ Evidence

The graph should represent the relationships correctly.

If a database record is deleted or archived, verify graph synchronization behavior.

Do not leave stale graph relationships without explicitly documenting why.

==================================================
18. AGENT ORCHESTRATOR TESTING
==================================================

Test:

ResearchManager
LiteratureAgent
PaperExtractionAgent
DatasetAgent
EDAAgent
ExperimentPlannerAgent
NLPAgent
TimeSeriesAgent
MLAgent
NNAgent
RLAgent
StatisticsAgent
EvidenceAgent
VerificationAgent
ReviewerAgent
ReproducibilityAgent

Do not require every agent to use an external LLM during automated tests.

Mock external LLM calls where necessary.

Verify:

- task creation
- task execution
- status
- runtime
- output
- confidence
- error handling
- persistence

Agent status:

QUEUED
→ RUNNING
→ COMPLETED

or

QUEUED
→ RUNNING
→ FAILED

==================================================
19. CHAT / TERMINAL TESTING
==================================================

The terminal-style chatbot is an important part of the product.

Do not redesign it.

Test:

- session creation
- message persistence
- project context
- model selection
- provider selection
- structured tool events
- agent events
- evidence references
- error events
- streaming where implemented

Verify that the terminal does NOT expose hidden chain-of-thought.

Only expose:

- user-visible reasoning summaries
- tool calls
- retrieved evidence
- actions
- results
- errors
- status updates

Example event sequence:

$ research start
→ literature.search
→ papers retrieved
→ extraction completed
→ gap analysis
→ evidence check
✓ research completed

==================================================
20. CUSTOM CHATBOT SECURITY TESTING
==================================================

This is CRITICAL.

Verify:

- API keys are never returned by GET endpoints
- API keys are not stored in frontend localStorage
- API keys are not logged
- API keys are not included in URLs
- API keys are not committed to Git
- environment variables are protected
- request validation exists
- provider/model configuration is validated

Test invalid credentials safely.

Never print secrets in test output.

==================================================
21. EVIDENCE & VERIFICATION TESTING
==================================================

Test:

Claim
→ Evidence
→ Verification

Verification statuses:

SUPPORTED
PARTIALLY_SUPPORTED
UNSUPPORTED
CONTRADICTED
REQUIRES_REVIEW

Verify that:

- claims cannot automatically become SUPPORTED without evidence
- evidence references remain traceable
- conflicting evidence is represented
- unsupported claims are not presented as facts

Do not fabricate evidence.

==================================================
22. REPRODUCIBILITY TESTING
==================================================

For every experiment test whether the system records:

- dataset version
- random seed
- model
- parameters
- Python version
- dependencies
- Git commit if available
- configuration
- metrics
- runtime

Run the same deterministic experiment twice.

Verify that the results are reproducible within expected numerical tolerance.

==================================================
23. REPORT GENERATION TESTING
==================================================

Test report generation.

Verify that reports include only information actually present in:

- project
- papers
- datasets
- experiments
- evidence
- verification
- reproducibility

Reports must not invent:

- citations
- findings
- experiment results
- statistical significance
- claims
- datasets

Test:

- Markdown
- HTML
- other implemented formats

==================================================
24. NOTIFICATION TESTING
==================================================

Test notifications for:

- experiment completed
- experiment failed
- agent completed
- verification requires review
- report ready
- EDA completed
- workflow failure

Verify:

- creation
- retrieval
- read/unread state
- timestamps
- association with project/run

==================================================
25. FRONTEND TESTING
==================================================

Do not redesign the frontend.

Verify every existing major page.

Pages include:

Home
Overview
Terminal Chat
My Projects
Literature & Papers
Datasets
EDA & Analytics
Experiments
Knowledge Graph
AI Agents
Evidence Matrix
Reproducibility
Settings
About Us
Contact Us

For every page test:

- page loads
- API request works
- loading state
- successful state
- empty state
- error state
- retry behavior
- navigation
- project context
- light mode
- dark mode

The existing visual design must remain intact.

==================================================
26. MOCK DATA REMOVAL VALIDATION
==================================================

Inspect:

frontend/src/data/mockData.js

Identify every piece of mock/static data.

For each item determine:

- must be replaced with backend API
- can remain as UI configuration
- can remain as static reference content

Remove mock data only when a real API replacement exists.

Do not leave the frontend appearing functional while silently using stale mock data.

==================================================
27. FRONTEND ↔ BACKEND CONTRACT TESTING
==================================================

Verify that frontend requests exactly match backend schemas.

Check:

- URL
- HTTP method
- query parameters
- path parameters
- request body
- response structure
- error structure
- pagination
- enums
- dates
- nullable fields

Fix mismatches on the correct layer.

Do not add frontend-specific hacks to compensate for incorrect backend schemas.

==================================================
28. LOADING / ERROR / EMPTY STATES
==================================================

Every API-driven page must handle:

LOADING

EMPTY

SUCCESS

ERROR

PARTIAL DATA

LONG RUNNING

RETRY

Do not display fake success states.

For example:

If an experiment is still running:

show RUNNING

not:

show completed metrics.

==================================================
29. SECURITY AUDIT
==================================================

Check:

- CORS
- SQL injection protection
- ORM parameterization
- input validation
- file upload validation
- path traversal
- unsafe file names
- oversized uploads
- secret exposure
- stack traces returned to frontend
- debug mode
- environment variables
- authentication boundaries if implemented
- authorization boundaries if implemented

Do not expose:

- database passwords
- API keys
- stack traces
- internal filesystem paths
- secrets

==================================================
30. FILE UPLOAD TESTING
==================================================

If paper/dataset upload exists, test:

- valid file
- unsupported file
- empty file
- oversized file
- malformed file
- duplicate file
- malicious filename
- path traversal attempt

Verify safe storage.

Do not execute uploaded files.

==================================================
31. PERFORMANCE TESTING
==================================================

Perform lightweight performance checks.

Measure:

- API response time
- database query time
- graph query time
- EDA runtime
- experiment startup time
- frontend initial load

Identify obvious:

- N+1 queries
- unnecessary repeated API calls
- oversized responses
- expensive graph traversals
- blocking operations

Do not prematurely optimize everything.

Fix only clear bottlenecks.

==================================================
32. LONG-RUNNING TASKS
==================================================

Identify operations that should not block the HTTP request:

- model training
- RL training
- large EDA
- paper extraction
- report generation
- graph synchronization

If background execution is already implemented:

test it.

If not implemented:

document it as a Phase 3/4 architecture issue rather than rewriting the entire backend.

Do not introduce unnecessary infrastructure unless required.

==================================================
33. EXTERNAL SERVICE FAILURE TESTING
==================================================

Simulate:

- LLM unavailable
- literature API unavailable
- Neo4j unavailable
- database unavailable
- dataset download unavailable
- timeout
- malformed external response
- rate limit

The application must:

- fail gracefully
- preserve existing data
- return meaningful errors
- never fabricate fallback results
- never expose credentials

==================================================
34. API DOCUMENTATION VALIDATION
==================================================

Verify:

/docs
/redoc
/openapi.json

Check that:

- endpoints are documented
- request schemas are correct
- response schemas are correct
- descriptions are meaningful
- enums are visible
- errors are represented where practical

==================================================
35. LOGGING & OBSERVABILITY
==================================================

Verify logs contain useful operational information:

- request ID
- endpoint
- status
- runtime
- experiment ID
- agent run ID
- project ID

Do NOT log:

- passwords
- API keys
- tokens
- full private documents
- sensitive user data

Use appropriate log levels:

DEBUG
INFO
WARNING
ERROR

==================================================
36. END-TO-END ACCEPTANCE TEST
==================================================

Run one complete end-to-end workflow.

Scenario:

1. Open Academic Research Agent.
2. Create project:

"Uncertainty-Aware Reinforcement Learning for Predictive Maintenance"

3. Add research question:

"Can uncertainty-aware reinforcement learning reduce maintenance cost and failure risk under cross-domain distribution shift?"

4. Attach/select a benchmark dataset.
5. Run EDA.
6. Inspect EDA results.
7. Create an experiment.
8. Run a baseline model.
9. Persist metrics.
10. Create/update Knowledge Graph entities.
11. Create a research claim.
12. Attach evidence.
13. Run verification.
14. Generate reproducibility record.
15. Generate report.
16. Verify dashboard reflects the entire workflow.

The complete workflow must use real backend data.

==================================================
37. FAILURE INJECTION TEST
==================================================

Repeat the end-to-end workflow while deliberately causing one failure.

Examples:

- invalid dataset
- model failure
- graph unavailable
- LLM unavailable
- malformed input

Verify:

- failure is captured
- database remains consistent
- UI shows failure state
- retry is possible where appropriate
- no false COMPLETED state appears

==================================================
38. TEST REPORT
==================================================

Create:

PHASE3_TEST_REPORT.md

Include:

1. Executive summary
2. Environment
3. Test strategy
4. Backend test results
5. Database test results
6. API test results
7. EDA test results
8. Experiment test results
9. Knowledge Graph test results
10. Agent test results
11. Chat test results
12. Evidence/verification results
13. Reproducibility results
14. Frontend test results
15. Security results
16. Performance results
17. End-to-end results
18. Failed tests
19. Fixed issues
20. Remaining issues
21. Recommended Phase 4 work

Use actual results.

Do NOT fabricate pass percentages.

==================================================
39. BUG SEVERITY
==================================================

Classify issues:

P0 — Critical
Application cannot start or data/security is severely compromised.

P1 — Major
Core functionality is broken.

P2 — Moderate
Important functionality has a defect but workaround exists.

P3 — Minor
UI, documentation, or low-impact issue.

Fix P0 and P1 issues before declaring Phase 3 complete.

==================================================
40. TEST EXECUTION RULE
==================================================

Do NOT run the entire test suite blindly after every small change.

Use:

1. targeted test
2. fix
3. rerun targeted test
4. related integration test
5. broader suite

Keep the development loop efficient.

==================================================
41. NO-FABRICATION RULE
==================================================

This rule applies throughout Phase 3.

NEVER fabricate:

- test results
- model metrics
- papers
- citations
- datasets
- evidence
- verification
- graph relationships
- experiment completion
- statistical results

If something cannot be tested, mark:

NOT TESTED

and explain why.

If something is mocked, explicitly mark:

MOCKED

If something is demo data, explicitly mark:

DEMO DATA

If something is unavailable:

UNAVAILABLE

==================================================
42. PHASE 3 COMPLETION CRITERIA
==================================================

Phase 3 is complete only when:

[ ] Backend starts successfully
[ ] Frontend starts successfully
[ ] Database migrations work
[ ] Seed process works
[ ] Seed is idempotent
[ ] Core API tests pass
[ ] Database integrity verified
[ ] Research project workflow works
[ ] Paper workflow works
[ ] Dataset workflow works
[ ] EDA produces real results
[ ] Experiments execute correctly
[ ] Metrics are validated
[ ] Knowledge Graph works
[ ] Graph synchronization works
[ ] Agent runs persist correctly
[ ] Terminal chat works
[ ] Evidence workflow works
[ ] Verification workflow works
[ ] Reproducibility works
[ ] Reports work
[ ] Notifications work
[ ] Frontend API integration works
[ ] Loading states work
[ ] Error states work
[ ] Empty states work
[ ] No unintended mock data remains
[ ] No secrets are exposed
[ ] External-service failures are handled
[ ] API documentation works
[ ] End-to-end workflow passes
[ ] Failure-injection workflow behaves correctly
[ ] P0/P1 bugs resolved
[ ] PHASE3_TEST_REPORT.md created

==================================================
43. FINAL OUTPUT
==================================================

At the end, provide a concise final report containing:

PHASE 3 STATUS

Implementation:
- Backend:
- Database:
- Frontend:
- APIs:
- EDA:
- Experiments:
- Knowledge Graph:
- Agents:
- Chat:
- Evidence:
- Verification:
- Reproducibility:
- Reports:

Testing:
- Unit tests:
- Integration tests:
- Frontend tests:
- E2E tests:
- Security tests:

Issues:
- P0:
- P1:
- P2:
- P3:

Files created/modified:

Recommended next phase:

IMPORTANT:
Do not declare Phase 3 complete merely because the application starts.

Phase 3 completion requires actual validation of the major workflows.

==================================================
START PHASE 3 NOW
==================================================

First:

1. Inspect the repository.
2. Inspect the current Phase 2 implementation state.
3. Create PHASE3_STATUS.md.
4. Identify the highest-priority missing/broken components.
5. Set up the testing infrastructure.
6. Run the first targeted tests.
7. Fix failures incrementally.
8. Continue until the Phase 3 completion criteria can be evaluated.

Do not redesign the frontend.
Do not rename the project.
Do not remove existing functionality.
Do not fabricate test results.
Do not silently replace real backend behavior with mocks.
```

### Recommended Phase 3 sequence

I would have Antigravity execute it in this order rather than trying to test everything simultaneously:

**1. Repository audit → 2. Backend startup → 3. DB/migrations → 4. Seed → 5. Core APIs → 6. EDA → 7. Experiments → 8. KG → 9. Agents → 10. Chat → 11. Evidence/verification → 12. Frontend integration → 13. E2E → 14. Security/performance → 15. Final report.**

This is deliberately a **testing/stabilization phase**, not another feature-building phase. Once this passes, Phase 4 can focus on things such as stronger agent orchestration, external literature APIs, background jobs/SSE, vector retrieval, authentication, deployment, and research-grade evaluation.
