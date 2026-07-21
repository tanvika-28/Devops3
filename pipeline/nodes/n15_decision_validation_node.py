"""
Node 15: Decision Validation Node (Manual Gate)
Validates remediation safety criteria before human/auto execution.
"""
from pipeline.state import AgentState

def decision_validation_node(state: AgentState) -> AgentState:
    sev = state.severity
    conf = state.prediction_confidence

    if conf >= 0.90:
        decision = "VALIDATED"
    else:
        decision = "REQUIRES_VERIFICATION"

    return state.evolve(decision_status=decision)
