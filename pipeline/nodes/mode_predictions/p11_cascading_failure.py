"""
Mode Prediction Node p11: CASCADING_FAILURE.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_cascading_failure(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    failed_spans = feats.get("failed_span_count", 0.0)
    p_failure_60s = min(round(0.60 + (failed_spans * 0.10), 4), 1.0)
    ttf_seconds = max(round(60.0 / max(failed_spans, 1.0), 1), 5.0)

    return {
        "mode": "CASCADING_FAILURE",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "multi_service_blast_velocity",
        "p_failure_60s": p_failure_60s
    }
