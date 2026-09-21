import networkx as nx

from app.seed_data import GRAPH_EDGES, GRAPH_NODES


class GraphService:
    def __init__(self) -> None:
        self.graph = nx.DiGraph()
        for node in GRAPH_NODES:
            self.graph.add_node(node["id"], **node)
        for edge in GRAPH_EDGES:
            self.graph.add_edge(edge["source"], edge["target"], label=edge["label"])

    def as_payload(self) -> dict:
        return {"nodes": GRAPH_NODES, "edges": GRAPH_EDGES, "backend": "networkx-fallback"}

    def stats(self) -> dict:
        return {
            "nodes": self.graph.number_of_nodes(),
            "edges": self.graph.number_of_edges(),
            "components": nx.number_weakly_connected_components(self.graph),
            "density": round(nx.density(self.graph), 3),
            "backend": "networkx-fallback",
        }

    def neighbors(self, node_id: str) -> list[dict]:
        return [self.graph.nodes[node] for node in self.graph.successors(node_id)]

    def search(self, q: str) -> list[dict]:
        query = q.lower()
        return [node for node in GRAPH_NODES if query in node["label"].lower() or query in node["type"].lower()]

    def path(self, source: str, target: str) -> dict:
        try:
            return {"path": nx.shortest_path(self.graph, source, target)}
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return {"path": []}


graph_service = GraphService()
