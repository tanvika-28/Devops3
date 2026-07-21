"""
LatencyExpert Agent: Evaluates LATENCY_SPIKE signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class LatencyExpert(BaseExpert):
    mode_name = "LATENCY_SPIKE"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        lat = feats.get("p99_latency", 0)
        tail_ratio = feats.get("tail_latency_ratio", 1.0)

        score = 0.0
        if lat > 350:
            score += 0.40
        if lat > 700:
            score += 0.35
        if tail_ratio > 3.0:
            score += 0.25

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "p99_latency": feats.get("p99_latency"),
            "tail_latency_ratio": feats.get("tail_latency_ratio"),
            "indicator": "Severe request response latency degradation affecting P99 SLAs",
        }
