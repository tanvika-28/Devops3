"""
Mode Prediction Node p10: DISK_IO_SATURATION.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_disk_io_saturation(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    disk = feats.get("disk_io_utilization", 0.0)
    p_failure_60s = min(round(disk * 1.1, 4), 1.0)
    ttf_seconds = max(round(200.0 * (1.0 - disk), 1), 10.0)

    return {
        "mode": "DISK_IO_SATURATION",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "iops_headroom_decay",
        "p_failure_60s": p_failure_60s
    }
