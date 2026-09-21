# 🚀 Academic Research Agent — Full-Stack Research Platform

An autonomous, verification-centered scientific research platform designed for automated literature exploration, EDA statistical profiling, ML/RL experiment execution, Neo4j Knowledge Graph grounding, and reproducibility audits.

---

## 🏗️ Architecture

- **Frontend**: React 18 + Vite + Tailwind CSS + Lucide Icons
- **Backend**: FastAPI (Python 3.11+) + Pydantic v2 + Uvicorn
- **Database**: PostgreSQL / SQLite with SQLAlchemy 2.0 ORM & Alembic migrations
- **Knowledge Graph**: Neo4j Python driver with resilient in-memory / NetworkX graph engine
- **Computation**: Pandas, NumPy, SciPy, Scikit-Learn, PyTorch, Statsmodels

---

## ⚡ Quickstart Guide

### 1. Backend Setup & Run

```powershell
cd backend
python -m pip install -r requirements.txt
python -m alembic upgrade head
python seed/seed_database.py
python -m uvicorn app.main:app --reload --port 8000
```

- **Interactive API Docs (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Alternative ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

### 2. Frontend Setup & Run

```powershell
cd frontend
npm install
npm run dev
```

- **Web Application**: [http://localhost:5173](http://localhost:5173) (or `http://localhost:3000`)

---

## 🧪 Automated Testing & Verification

Run the comprehensive 34-test backend verification suite:

```powershell
cd backend
python -m pytest tests -v
```

Build the production frontend bundle:

```powershell
cd frontend
npm run build
```

---

## 📋 Features

1. **Research Workspaces**: Multi-project tracking with questions, hypotheses, gaps, and progress.
2. **Dynamic Terminal Chat**: Live tool execution logging (`literature.search`, `eda.profile`, `evidence.verify`), custom LLM selection (`/models`), and claim grounding.
3. **Literature & Extraction Engine**: Automated metadata parsing, DOI tracking, and empirical claim extraction.
4. **Real EDA Engine**: Real Pandas/SciPy variance calculation, Pearson correlation matrices, and data leakage checks.
5. **Experiment Engine**: Real execution of Scikit-Learn (Random Forest, SVM), PyTorch (LSTM), and RL (PPO/Gym Turbofan simulation) with actual metric tracking.
6. **Knowledge Graph**: Interactive node-edge visualization grounded in live Neo4j / NetworkX graph relationships.
7. **Traceable Evidence & Verification**: Claim-to-citation span verification with deterministic audit ledger.
8. **Reproducibility Audit**: Deterministic seeds, dependency versioning, and delta tolerance verification.
