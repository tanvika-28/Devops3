"""
Mode Prediction Node p12: UNKNOWN.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_unknown(state: AgentState) -> Dict[str, Any]:
    return {
        "mode": "UNKNOWN",
        "ttf_seconds": None,
        "ttf_source": "unmapped_pattern",
        "p_failure_60s": 0.50
    }
