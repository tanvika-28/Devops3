"""
Node 12: severity_update_node
Re-evaluates severity based on Time-To-Failure (TTF) urgency.
"""
from pipeline.state import AgentState

def severity_update_node(state: AgentState) -> AgentState:
    """Revises preliminary severity if failure imminent (< 60s)."""
    current_sev = state.preliminary_severity
    ttf = state.ttf_seconds

    if ttf is not None and ttf < 60.0 and current_sev in ("P2", "P3"):
        revised = "P1" if current_sev == "P2" else "P2"
        reason = f"Severity escalated due to imminent failure (TTF={ttf}s)"
        return state.evolve(severity=revised, severity_reason=reason)

    return state.evolve(severity=current_sev)
