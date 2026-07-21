"""
DiskExpert Agent: Evaluates DISK_IO_SATURATION signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class DiskExpert(BaseExpert):
    mode_name = "DISK_IO_SATURATION"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        disk = feats.get("disk_io_utilization", 0)
        lat = feats.get("p99_latency", 0)

        score = 0.0
        if disk > 0.75:
            score += 0.50
        if disk > 0.90:
            score += 0.35
        if lat > 300:
            score += 0.15

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "disk_io_utilization": feats.get("disk_io_utilization"),
            "indicator": "Disk I/O bandwidth saturated causing synchronous write blocking",
        }
