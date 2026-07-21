"""
Mode Prediction Node p09: RETRY_STORM.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_retry_storm(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    retry = feats.get("retry_rate", 0.0)
    p_failure_60s = min(round(retry * 2.0, 4), 1.0)
    ttf_seconds = max(round(120.0 * (1.0 - retry), 1), 8.0)

    return {
        "mode": "RETRY_STORM",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "retry_cascade_multiplier",
        "p_failure_60s": p_failure_60s
    }
