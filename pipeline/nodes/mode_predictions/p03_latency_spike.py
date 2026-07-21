"""
Mode Prediction Node p03: LATENCY_SPIKE.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_latency_spike(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    lat = feats.get("p99_latency", 0.0)
    p_failure_60s = min(round(lat / 1000.0, 4), 1.0)
    ttf_seconds = max(round(600.0 - lat, 1), 15.0)

    return {
        "mode": "LATENCY_SPIKE",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "latency_slope_projection",
        "p_failure_60s": p_failure_60s
    }
