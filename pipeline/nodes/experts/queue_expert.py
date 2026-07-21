"""
QueueExpert Agent: Evaluates QUEUE_BACKUP signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class QueueExpert(BaseExpert):
    mode_name = "QUEUE_BACKUP"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        queue = feats.get("thread_pool_queue", 0)
        lat = feats.get("p99_latency", 0)

        score = 0.0
        if queue > 100:
            score += 0.50
        if queue > 300:
            score += 0.35
        if lat > 300:
            score += 0.15

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "thread_pool_queue": feats.get("thread_pool_queue"),
            "indicator": "Worker thread pool queue length exceeding ingestion capacity",
        }
