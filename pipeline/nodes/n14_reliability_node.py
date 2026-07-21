"""
Node 14: reliability_node
Calculates Weibull distribution MTBF and MTTR reliability statistics.
"""
import math
from pipeline.state import AgentState

def reliability_node(state: AgentState) -> AgentState:
    """Computes Weibull MTBF / MTTR statistics for current failure mode."""
    mode = state.predicted_failure_mode
    if mode == "NONE":
        return state

    # Synthetic Weibull shape (k) and scale (lambda) params
    k_shape = 1.8  # Wear-out / aging failure rate
    lambda_scale = 120.0  # Hours

    # Gamma function approximation for MTBF = lambda * Gamma(1 + 1/k)
    mtbf_hours = round(lambda_scale * math.gamma(1 + (1 / k_shape)), 2)
    mttr_hours = 0.45  # 27 minutes average recovery time

    state.evidence["reliability_weibull"] = {
        "shape_k": k_shape,
        "scale_lambda": lambda_scale,
        "mtbf_hours": mtbf_hours,
        "mttr_hours": mttr_hours,
    }

    return state
