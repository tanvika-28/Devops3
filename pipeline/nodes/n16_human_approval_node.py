"""
Node 16: Human Approval Node (Conditional)
Gatekeeper for P1/Critical actions requiring explicit human authorization.
"""
from pipeline.state import AgentState

def human_approval_node(state: AgentState) -> AgentState:
    sev = state.severity

    if sev in ("P1", "P2"):
        approval = "PENDING_HUMAN_REVIEW"
        auto_rem = False
    else:
        approval = "AUTO_APPROVED"
        auto_rem = True

    return state.evolve(
        approval_status=approval,
        auto_remediated=auto_rem,
        resolution_status="IN_PROGRESS" if approval == "PENDING_HUMAN_REVIEW" else "AUTO_RESOLVED"
    )
