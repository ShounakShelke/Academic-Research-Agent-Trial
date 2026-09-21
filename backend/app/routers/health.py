from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import get_db
from app.services.graph_service import GraphService

router = APIRouter(tags=["Health"])

@router.get("/health")
@router.get("/api/health")
def health_check(db: Session = Depends(get_db)):
    # Check DB connection
    db_status = "healthy"
    try:
        db.execute(text("SELECT 1"))
    except Exception as e:
        db_status = f"unhealthy: {str(e)}"
        
    # Check Graph engine
    graph_status = "healthy (in-memory/NetworkX active)"
    try:
        stats = GraphService.get_instance().get_stats()
        graph_status = f"healthy ({stats.total_nodes} nodes, {stats.total_relationships} edges)"
    except Exception as e:
        graph_status = f"degraded: {str(e)}"
        
    return {
        "status": "healthy" if db_status == "healthy" else "degraded",
        "service": "Academic Research Agent Backend",
        "version": "2.0.0",
        "database": db_status,
        "knowledge_graph": graph_status
    }
