"""
Node 7: Initial Severity Node
Computes base severity (P1-P4) using threshold evaluation results.
"""
from pipeline.state import AgentState

def initial_severity_node(state: AgentState) -> AgentState:
    ts = state.threshold_status
    critical_count = sum(1 for v in ts.values() if v == "CRITICAL")
    warning_count = sum(1 for v in ts.values() if v == "WARNING")

    if critical_count >= 2:
        initial_sev = "P1"
    elif critical_count >= 1 or warning_count >= 3:
        initial_sev = "P2"
    elif warning_count >= 1:
        initial_sev = "P3"
    else:
        initial_sev = "P4"

    return state.evolve(
        initial_severity=initial_sev,
        preliminary_severity=initial_sev
    )
