"""
Mode Prediction Node p07: DEPENDENCY_TIMEOUT.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_dependency_timeout(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    lat = feats.get("p99_latency", 0.0)
    p_failure_60s = min(round(lat / 800.0, 4), 1.0)
    ttf_seconds = max(round(300.0 - (lat * 0.3), 1), 12.0)

    return {
        "mode": "DEPENDENCY_TIMEOUT",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "grpc_deadline_projection",
        "p_failure_60s": p_failure_60s
    }
