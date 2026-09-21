import networkx as nx
from typing import Dict, Any, List, Optional
from app.config import settings
from app.schemas import GraphNode, GraphEdge, GraphResponse, GraphStats

class GraphService:
    _instance = None
    _nx_graph: nx.DiGraph = None
    _node_metadata: Dict[str, Dict[str, Any]] = {}

    def __init__(self):
        self.nx_graph = nx.DiGraph()
        self.node_metadata = {}
        self._init_default_graph()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = GraphService()
        return cls._instance

    def _init_default_graph(self):
        """Initializes default research graph nodes and relationships."""
        nodes = [
            {"id": "n1", "label": "Autonomous Multi-Agent Lit Review", "type": "Paper", "year": 2025, "color": "#1C3FE0", "properties": {"doi": "10.48550/arXiv.2501.08921", "venue": "NeurIPS 2025"}},
            {"id": "n2", "label": "Graph-Guided Citation Traversal", "type": "Paper", "year": 2024, "color": "#1C3FE0", "properties": {"doi": "10.48550/arXiv.2403.11204", "venue": "ICLR 2024"}},
            {"id": "n3", "label": "LayoutParser-Bio", "type": "Paper", "year": 2024, "color": "#1C3FE0", "properties": {"doi": "10.1016/j.jbi.2024.104612", "venue": "ACL 2024"}},
            {"id": "n4", "label": "NASA C-MAPSS (FD002)", "type": "Dataset", "color": "#0891B2", "properties": {"size": "142.8 MB", "domain": "Prognostics"}},
            {"id": "n5", "label": "Uncertainty-Aware PPO Policy", "type": "Method", "color": "#7057D9", "properties": {"family": "Reinforcement Learning"}},
            {"id": "n6", "label": "Citation Hallucination Reduction", "type": "Finding", "color": "#168A5A", "properties": {"delta": "-88% hallucination"}},
            {"id": "n7", "label": "High Sensor Noise Under Distribution Shift", "type": "ResearchGap", "color": "#E11D48", "properties": {"severity": "High"}},
            {"id": "n8", "label": "Dr. Aris Thorne", "type": "Author", "color": "#F59E0B", "properties": {"affiliation": "Stanford AI Lab"}},
            {"id": "n9", "label": "Sophia Chen", "type": "Author", "color": "#F59E0B", "properties": {"affiliation": "MIT CSAIL"}},
            {"id": "n10", "label": "Predictive Maintenance", "type": "ResearchArea", "color": "#6366F1", "properties": {"field": "Aerospace & ML"}}
        ]
        
        edges = [
            {"source": "n1", "target": "n2", "label": "CITES"},
            {"source": "n1", "target": "n3", "label": "USES_METHOD"},
            {"source": "n5", "target": "n4", "label": "EVALUATES"},
            {"source": "n1", "target": "n6", "label": "REPORTS_METRIC"},
            {"source": "n2", "target": "n6", "label": "SUPPORTS"},
            {"source": "n1", "target": "n8", "label": "AUTHORED_BY"},
            {"source": "n2", "target": "n9", "label": "AUTHORED_BY"},
            {"source": "n5", "target": "n7", "label": "ADDRESSES"},
            {"source": "n4", "target": "n10", "label": "BELONGS_TO"}
        ]
        
        for n in nodes:
            self.add_node(n["id"], n["label"], n["type"], n.get("year"), n.get("color"), n.get("properties", {}))
            
        for e in edges:
            self.add_edge(e["source"], e["target"], e["label"])

    def add_node(self, node_id: str, label: str, node_type: str, year: Optional[int] = None, color: Optional[str] = None, properties: Dict[str, Any] = None):
        self.nx_graph.add_node(node_id, label=label, type=node_type, year=year)
        self.node_metadata[node_id] = {
            "id": node_id,
            "label": label,
            "type": node_type,
            "year": year,
            "color": color or self._get_color_for_type(node_type),
            "properties": properties or {}
        }

    def add_edge(self, source: str, target: str, label: str, weight: float = 1.0):
        self.nx_graph.add_edge(source, target, label=label, weight=weight)

    def _get_color_for_type(self, node_type: str) -> str:
        color_map = {
            "Paper": "#1C3FE0",
            "Dataset": "#0891B2",
            "Method": "#7057D9",
            "Finding": "#168A5A",
            "Author": "#F59E0B",
            "ResearchGap": "#E11D48",
            "Hypothesis": "#EC4899",
            "Claim": "#8B5CF6",
            "Experiment": "#10B981",
            "ResearchArea": "#6366F1",
            "Institution": "#64748B"
        }
        return color_map.get(node_type, "#3B82F6")

    def get_graph(self, limit: int = 150) -> GraphResponse:
        nodes = []
        for nid in list(self.nx_graph.nodes())[:limit]:
            meta = self.node_metadata.get(nid, {"id": nid, "label": nid, "type": "Entity", "color": "#3B82F6", "properties": {}})
            nodes.append(GraphNode(**meta))
            
        edges = []
        for u, v, data in list(self.nx_graph.edges(data=True))[:limit]:
            if u in [n.id for n in nodes] and v in [n.id for n in nodes]:
                edges.append(GraphEdge(
                    source=u,
                    target=v,
                    label=data.get("label", "RELATION"),
                    weight=data.get("weight", 1.0)
                ))
                
        return GraphResponse(nodes=nodes, edges=edges)

    def get_node(self, node_id: str) -> Optional[GraphNode]:
        if node_id in self.node_metadata:
            return GraphNode(**self.node_metadata[node_id])
        return None

    def get_neighbors(self, node_id: str) -> GraphResponse:
        if node_id not in self.nx_graph:
            return GraphResponse(nodes=[], edges=[])
            
        neighbor_ids = set(self.nx_graph.neighbors(node_id)).union(self.nx_graph.predecessors(node_id))
        neighbor_ids.add(node_id)
        
        nodes = [GraphNode(**self.node_metadata[nid]) for nid in neighbor_ids if nid in self.node_metadata]
        edges = []
        for u, v, data in self.nx_graph.edges(data=True):
            if u in neighbor_ids and v in neighbor_ids:
                edges.append(GraphEdge(source=u, target=v, label=data.get("label", "RELATION"), weight=data.get("weight", 1.0)))
                
        return GraphResponse(nodes=nodes, edges=edges)

    def search(self, query: str) -> List[GraphNode]:
        q = query.lower()
        results = []
        for meta in self.node_metadata.values():
            if q in meta["label"].lower() or q in meta["type"].lower():
                results.append(GraphNode(**meta))
        return results

    def get_stats(self) -> GraphStats:
        nodes_by_type = {}
        for meta in self.node_metadata.values():
            t = meta["type"]
            nodes_by_type[t] = nodes_by_type.get(t, 0) + 1
            
        return GraphStats(
            total_nodes=self.nx_graph.number_of_nodes(),
            total_relationships=self.nx_graph.number_of_edges(),
            papers_count=nodes_by_type.get("Paper", 0),
            methods_count=nodes_by_type.get("Method", 0),
            datasets_count=nodes_by_type.get("Dataset", 0),
            claims_count=nodes_by_type.get("Claim", 0),
            institutions_count=nodes_by_type.get("Institution", 0)
        )

    def find_path(self, from_id: str, to_id: str) -> Optional[List[str]]:
        try:
            return nx.shortest_path(self.nx_graph, source=from_id, target=to_id)
        except Exception:
            return None
