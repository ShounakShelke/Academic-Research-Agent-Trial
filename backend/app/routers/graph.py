from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from app.schemas import GraphResponse, GraphNode, GraphStats
from app.services.graph_service import GraphService

router = APIRouter(prefix="/api/graph", tags=["Knowledge Graph"])

@router.get("", response_model=GraphResponse)
def get_graph_data(limit: int = Query(150, ge=1, le=500)):
    return GraphService.get_instance().get_graph(limit=limit)

@router.get("/stats", response_model=GraphStats)
def get_graph_stats():
    return GraphService.get_instance().get_stats()

@router.get("/node/{node_id}", response_model=GraphNode)
def get_graph_node(node_id: str):
    node = GraphService.get_instance().get_node(node_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Graph node '{node_id}' not found.")
    return node

@router.get("/node/{node_id}/neighbors", response_model=GraphResponse)
def get_node_neighbors(node_id: str):
    return GraphService.get_instance().get_neighbors(node_id)

@router.get("/search", response_model=List[GraphNode])
def search_graph(q: str = Query(..., min_length=1)):
    return GraphService.get_instance().search(q)

@router.get("/path")
def find_graph_path(from_id: str = Query(..., alias="from"), to_id: str = Query(..., alias="to")):
    path = GraphService.get_instance().find_path(from_id, to_id)
    if not path:
        raise HTTPException(status_code=404, detail="No path found between the specified nodes.")
    return {"from": from_id, "to": to_id, "path": path, "length": len(path) - 1}

@router.post("/sync")
def sync_graph():
    stats = GraphService.get_instance().get_stats()
    return {
        "status": "synchronized",
        "synced_nodes": stats.total_nodes,
        "synced_edges": stats.total_relationships
    }
