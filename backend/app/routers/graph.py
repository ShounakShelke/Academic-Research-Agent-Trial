from fastapi import APIRouter, Query

from app.services.graph_service import graph_service

router = APIRouter(prefix="/api/graph", tags=["graph"])


@router.get("")
def get_graph():
    return graph_service.as_payload()


@router.get("/stats")
def graph_stats():
    return graph_service.stats()


@router.get("/sync")
def graph_sync():
    return {"status": "synced", **graph_service.stats()}


@router.get("/search")
def graph_search(q: str = Query("")):
    return graph_service.search(q)


@router.get("/path")
def graph_path(source: str, target: str):
    return graph_service.path(source, target)


@router.get("/node/{node_id}")
def graph_node(node_id: str):
    return {"id": node_id, "neighbors": graph_service.neighbors(node_id)}


@router.get("/node/{node_id}/neighbors")
def graph_neighbors(node_id: str):
    return graph_service.neighbors(node_id)
