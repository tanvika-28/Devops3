"""
Mode Prediction Node p04: ERROR_STORM.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_error_storm(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    err_ratio = feats.get("error_span_ratio", 0.0)
    p_failure_60s = min(round(err_ratio * 1.5, 4), 1.0)
    ttf_seconds = max(round(120.0 * (1.0 - err_ratio), 1), 5.0)

    return {
        "mode": "ERROR_STORM",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "error_rate_acceleration",
        "p_failure_60s": p_failure_60s
    }
