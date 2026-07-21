"""
Node 16: notify_node
Queries routing table and on-call roster to dispatch incident notifications.
"""
import time
from pipeline.state import AgentState

ROUTING_TABLE = {
    ("MEMORY_LEAK", "P1"): "Primary On-Call SRE",
    ("MEMORY_LEAK", "P2"): "Platform Engineer",
    ("CPU_SATURATION", "P1"): "Primary On-Call SRE",
    ("CPU_SATURATION", "P2"): "Infrastructure Lead",
    ("CASCADING_FAILURE", "P1"): "Incident Commander",
    ("DB_SLOWDOWN_CACHE_STAMPEDE", "P2"): "Database Administrator",
}

ROSTER_TABLE = {
    "Primary On-Call SRE": "Alex Mercer (sre-lead@devops.org)",
    "Incident Commander": "Sarah Connor (commander@devops.org)",
    "Platform Engineer": "David Zhang (platform@devops.org)",
    "Infrastructure Lead": "Elena Rostova (infra@devops.org)",
    "Database Administrator": "Marcus Vance (dba@devops.org)",
}

def notify_node(state: AgentState) -> AgentState:
    """Dispatches page to on-call role."""
    if state.predicted_failure_mode == "NONE":
        return state

    key = (state.predicted_failure_mode, state.severity)
    role = ROUTING_TABLE.get(key, "Primary On-Call SRE")
    name = ROSTER_TABLE.get(role, "Default On-Call Engineer")

    return state.evolve(
        notified_role=role,
        notified_name=name,
        notified_at=time.time()
    )
