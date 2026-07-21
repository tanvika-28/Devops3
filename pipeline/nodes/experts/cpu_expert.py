"""
CpuExpert Agent: Evaluates CPU_SATURATION signals (CPU > 85%, Thread Queue > 100, Latency correlation).
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class CpuExpert(BaseExpert):
    mode_name = "CPU_SATURATION"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        cpu = feats.get("cpu_utilization", 0)
        queue = feats.get("thread_pool_queue", 0)
        lat = feats.get("p99_latency", 0)
        mem = feats.get("memory_utilization", 0)

        score = 0.0
        if cpu > 80:
            score += 0.40
        if cpu > 90:
            score += 0.25
        if queue > 50:
            score += 0.20
        if lat > 300:
            score += 0.10
        if mem < 0.85:
            score += 0.05  # Memory stable reinforces CPU isolation

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "cpu_utilization": feats.get("cpu_utilization"),
            "thread_pool_queue": feats.get("thread_pool_queue"),
            "p99_latency": feats.get("p99_latency"),
            "indicator": "CPU utilization crossed high threshold causing thread queue backing up",
        }
