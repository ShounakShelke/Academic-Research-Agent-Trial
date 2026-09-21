from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import settings
from app.database import engine, Base
from app.routers import (
    health,
    research,
    literature,
    datasets,
    eda,
    experiments,
    graph,
    claims,
    reproducibility,
    agents,
    chat,
    notifications,
    reports,
    stats
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables on startup
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Academic Research Agent Full-Stack Backend — Automated literature extraction, EDA profiling, experiment execution, Neo4j knowledge graph grounding, and evidence verification.",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS Configuration
origins = [
    settings.FRONTEND_URL,
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(health.router)
app.include_router(research.router)
app.include_router(literature.router)
app.include_router(datasets.router)
app.include_router(eda.router)
app.include_router(experiments.router)
app.include_router(graph.router)
app.include_router(claims.router)
app.include_router(reproducibility.router)
app.include_router(agents.router)
app.include_router(chat.router)
app.include_router(notifications.router)
app.include_router(reports.router)
app.include_router(stats.router)

@app.get("/")
def root():
    return {
        "project": settings.PROJECT_NAME,
        "status": "online",
        "docs": "/docs",
        "health": "/health"
    }
