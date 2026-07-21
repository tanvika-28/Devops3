"""
Node 11: Severity Update Node
Recalculates severity using forecasted TTF, confidence, and blast radius.
"""
from pipeline.state import AgentState

def severity_update_node(state: AgentState) -> AgentState:
    sev = state.initial_severity
    ttf = state.ttf_seconds or 999.0
    reason = "Initial base severity retained"

    if ttf < 300:  # < 5 mins
        sev = "P1"
        reason = f"Emergency Escalation: TTF = {ttf:.0f}s (< 300s)"
    elif ttf < 900 and sev in ("P3", "P4"):  # < 15 mins
        sev = "P2"
        reason = f"High Urgency Escalation: TTF = {ttf:.0f}s (< 900s)"

    return state.evolve(
        updated_severity=sev,
        severity=sev,
        severity_reason=reason
    )
