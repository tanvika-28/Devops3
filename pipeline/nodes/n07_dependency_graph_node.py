"""
Node 07: dependency_graph_node
Uses NetworkX to build a directed service topology graph from trace spans,
traverses backwards from symptoms, and identifies root cause service and blast radius.
"""
import networkx as nx
from pipeline.state import AgentState

def dependency_graph_node(state: AgentState) -> AgentState:
    """Builds service dependency graph from trace spans and pinpoints root cause service."""
    spans = state.raw_spans or []

    G = nx.DiGraph()

    # Default fallback nodes if no spans present
    G.add_edge("frontend", "api-gateway")
    G.add_edge("api-gateway", "order-svc")
    G.add_edge("order-svc", "payment-svc")
    G.add_edge("payment-svc", "redis-cache")
    G.add_edge("payment-svc", "database")

    anomalous_services = set()

    for span in spans:
        parent = span.get("parent")
        svc = span.get("service")
        status = span.get("status", "OK")
        duration = span.get("duration_ms", 0)

        if parent and svc:
            G.add_edge(parent, svc, latency=duration, status=status)

        if status in ("ERROR", "FAIL", "SLOW") or duration > 400:
            if svc:
                anomalous_services.add(svc)

    # If no trace errors, pick based on metrics / failure mode
    if not anomalous_services and state.predicted_failure_mode != "NONE":
        mode = state.predicted_failure_mode
        if "DB" in mode or "CACHE" in mode:
            anomalous_services.add("redis-cache")
            anomalous_services.add("database")
        elif "MEMORY" in mode:
            anomalous_services.add("payment-svc")
        elif "CPU" in mode:
            anomalous_services.add("order-svc")
        else:
            anomalous_services.add("api-gateway")

    # Traverse backwards from leaves to find deepest / earliest anomaly
    root_cause_service = None
    if anomalous_services:
        # Sort by topological depth (deepest node in dependency tree is root cause)
        sorted_nodes = list(nx.topological_sort(G)) if nx.is_directed_acyclic_graph(G) else list(G.nodes())
        for node in reversed(sorted_nodes):
            if node in anomalous_services:
                root_cause_service = node
                break

    if not root_cause_service and G.nodes():
        root_cause_service = "redis-cache"

    # Compute blast radius (all downstream dependent services)
    blast_radius = []
    if root_cause_service and G.has_node(root_cause_service):
        blast_radius = list(nx.ancestors(G, root_cause_service))

    adj_dict = {n: list(G.successors(n)) for n in G.nodes()}

    return state.evolve(
        dependency_graph=adj_dict,
        root_cause_service=root_cause_service,
        blast_radius_services=blast_radius,
        blast_size=len(blast_radius)
    )
