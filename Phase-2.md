# Phase 2 Implementation Notes

Implemented the full-stack integration plan in a pragmatic, runnable form:

- FastAPI app with CORS, `/docs`, health checks, and REST routers for research, papers, datasets, EDA, experiments, graph, evidence, reproducibility, agents, chat, notifications, reports, and statistics.
- SQLAlchemy 2.x ORM models for the planned relational entities with SQLite by default and PostgreSQL support through `DATABASE_URL`.
- Seed script and startup bootstrap for realistic academic projects, papers, datasets, experiments, claims, agent runs, reproducibility records, and graph payloads.
- NetworkX knowledge graph fallback exposed through graph endpoints.
- Pandas EDA profiling, deterministic experiment simulation, SciPy statistical tests, chat orchestration, and report generation services.
- React API client modules and live data integration while preserving the existing visual design and local mock fallback behavior.

## Run

```powershell
cd backend
pip install -r requirements.txt
python seed\seed_database.py
uvicorn app.main:app --reload --port 8000
```

```powershell
cd frontend
npm install
npm run dev
```

## Verify

```powershell
cd backend
python -m pytest tests -v
```

```powershell
cd frontend
npm run build
```
