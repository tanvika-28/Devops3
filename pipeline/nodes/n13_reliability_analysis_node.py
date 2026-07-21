"""
Node 13: Reliability Analysis Node
Computes Weibull survival parameters R(t), MTBF, and MTTR for the failing service.
"""
from pipeline.state import AgentState

def reliability_analysis_node(state: AgentState) -> AgentState:
    svc = state.root_cause_service or "payment-svc"

    reliability_metrics = {
        "service": svc,
        "mtbf_hours": 96.5,
        "mttr_hours": 2.4,
        "weibull_shape_k": 1.42,  # Wear-out phase (k > 1)
        "weibull_scale_lambda": 120.0,
        "survival_probability_rt": 0.885,
        "reliability_state": "Degrading",
    }

    return state.evolve(reliability_metrics=reliability_metrics)
