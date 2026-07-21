"""
Mode Prediction Node p01: MEMORY_LEAK (Linear extrapolation of heap growth to OOM limit).
"""
from typing import Dict, Any
from pipeline.state import AgentState

MAX_HEAP_MB = 3800.0

def predict_memory_leak(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    heap_mb = feats.get("heap_mb", 180.0)
    growth_rate = feats.get("heap_growth_rate", 5.0)  # MB per step (2s)

    if growth_rate > 0.5:
        remaining_mb = max(MAX_HEAP_MB - heap_mb, 0.0)
        ttf_steps = remaining_mb / growth_rate
        ttf_seconds = round(ttf_steps * 2.0, 1)
        source = "linear_heap_extrapolation"
    else:
        ttf_seconds = 600.0
        source = "default_safe_estimate"

    mem_util = feats.get("memory_utilization", 0.0)
    p_failure_60s = min(round(mem_util * 1.2, 4), 1.0)

    return {
        "mode": "MEMORY_LEAK",
        "ttf_seconds": ttf_seconds,
        "ttf_source": source,
        "p_failure_60s": p_failure_60s
    }
