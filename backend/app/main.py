from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import Base, SessionLocal, engine
from app.models import *  # noqa: F403 - ensure SQLAlchemy metadata sees all models
from app.routers import agents, chat, datasets, eda, evidence, experiments, graph, health, literature, notifications, reports, reproducibility, research, stats
from app.services.seed_service import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_database(db)
    yield


settings = get_settings()
app = FastAPI(
    title="Academic Research Agent API",
    description="Full-stack Phase 2 backend for research orchestration, experiments, evidence, and graph exploration.",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

for router in [
    health.router,
    research.router,
    literature.router,
    datasets.router,
    eda.router,
    experiments.router,
    graph.router,
    evidence.router,
    reproducibility.router,
    agents.router,
    chat.router,
    notifications.router,
    reports.router,
    stats.router,
]:
    app.include_router(router)
