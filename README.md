# Academic Research Agent

Phase 2 adds a FastAPI backend, SQLAlchemy database layer, seeded research data, graph/EDA/experiment services, verification APIs, terminal chat, and live frontend integration.

## Quick Start

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python seed\seed_database.py
uvicorn app.main:app --reload --port 8000
```

API docs are available at `http://localhost:8000/docs`.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The UI calls the backend when available and falls back to local demo data if the API is offline.

## Useful Checks

```powershell
cd backend
python -m pytest tests -v

cd ..\frontend
npm run build
```
