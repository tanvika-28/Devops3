"""
Node 15: human_gate_node
Determines whether incident is auto-resolved or requires human approval.
"""
from pipeline.state import AgentState

def human_gate_node(state: AgentState) -> AgentState:
    """Sets resolution_status based on auto_remediated flag."""
    if state.predicted_failure_mode == "NONE":
        return state.evolve(resolution_status="HEALTHY")

    if state.auto_remediated:
        status = "AUTO_RESOLVED"
    else:
        status = "PENDING_HUMAN_REVIEW"

    return state.evolve(resolution_status=status)
