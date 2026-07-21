"""
Mode Prediction Node p02: CPU_SATURATION.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_cpu_saturation(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    cpu = feats.get("cpu_utilization", 0.0)

    if cpu > 85:
        ttf_seconds = max(round((100.0 - cpu) * 3.0, 1), 10.0)
        source = "cpu_headroom_decay"
    else:
        ttf_seconds = 300.0
        source = "cpu_normal"

    p_failure_60s = min(round((cpu / 100.0) ** 2, 4), 1.0)

    return {
        "mode": "CPU_SATURATION",
        "ttf_seconds": ttf_seconds,
        "ttf_source": source,
        "p_failure_60s": p_failure_60s
    }
