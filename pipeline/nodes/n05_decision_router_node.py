"""
Node 05: decision_router_node
Determines which Expert Agents to activate based on classifier confidence thresholds.
"""
from pipeline.state import AgentState

CONFIDENCE_THRESHOLD = 0.90
TOP_N_EXPERTS = 3

def decision_router_node(state: AgentState) -> AgentState:
    """Selects active expert agents for parallel evaluation."""
    if not state.classifier_output or not state.classifier_output.softmax:
        return state.evolve(active_experts=["UNKNOWN"])

    softmax = state.classifier_output.softmax
    sorted_modes = sorted(softmax.items(), key=lambda x: -x[1])
    top_mode, top_conf = sorted_modes[0]

    if top_conf >= CONFIDENCE_THRESHOLD:
        active_experts = [top_mode]
    else:
        active_experts = [mode for mode, prob in sorted_modes[:TOP_N_EXPERTS] if prob >= 0.08]

    if not active_experts:
        active_experts = [top_mode]

    return state.evolve(active_experts=active_experts)
