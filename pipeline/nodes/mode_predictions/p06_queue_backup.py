"""
Mode Prediction Node p06: QUEUE_BACKUP.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_queue_backup(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    queue = feats.get("thread_pool_queue", 0.0)
    p_failure_60s = min(round(queue / 500.0, 4), 1.0)
    ttf_seconds = max(round(240.0 - (queue * 0.5), 1), 10.0)

    return {
        "mode": "QUEUE_BACKUP",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "queue_drain_capacity",
        "p_failure_60s": p_failure_60s
    }
