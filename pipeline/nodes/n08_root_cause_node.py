"""
Node 08: root_cause_node
Generates human-readable narrative explaining diagnosis, root cause service, and blast radius.
"""
from pipeline.state import AgentState
from pipeline.llm_helper import generate_root_cause_narrative

def root_cause_node(state: AgentState) -> AgentState:
    """Generates narrative root cause description."""
    narrative = generate_root_cause_narrative(
        failure_mode=state.predicted_failure_mode,
        root_cause_service=state.root_cause_service or "unknown-service",
        blast_radius=state.blast_radius_services,
        evidence=state.evidence
    )

    return state.evolve(root_cause_narrative=narrative)
