from app.services.graph_service import GraphService

def test_knowledge_graph_node_and_edge_traversal():
    graph_service = GraphService.get_instance()
    
    # Add nodes
    graph_service.add_node("test-p1", "Test Paper on RL", "Paper", 2025)
    graph_service.add_node("test-m1", "PPO Policy Head", "Method")
    graph_service.add_edge("test-p1", "test-m1", "USES_METHOD")
    
    # Check node retrieval
    node = graph_service.get_node("test-p1")
    assert node is not None
    assert node.label == "Test Paper on RL"
    assert node.type == "Paper"
    
    # Check neighbors
    neighbors = graph_service.get_neighbors("test-p1")
    assert any(n.id == "test-m1" for n in neighbors.nodes)
    assert any(e.label == "USES_METHOD" for e in neighbors.edges)

def test_knowledge_graph_stats():
    stats = GraphService.get_instance().get_stats()
    assert stats.total_nodes > 0
    assert stats.total_relationships > 0
    assert stats.papers_count >= 0

