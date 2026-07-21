"""
CascadeExpert Agent: Evaluates CASCADING_FAILURE signals across trace dependencies.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class CascadeExpert(BaseExpert):
    mode_name = "CASCADING_FAILURE"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        failed_spans = feats.get("failed_span_count", 0)
        error_ratio = feats.get("error_span_ratio", 0)
        lat = feats.get("p99_latency", 0)

        score = 0.0
        if failed_spans >= 2:
            score += 0.35
        if error_ratio > 0.30:
            score += 0.35
        if lat > 500:
            score += 0.20
        if len(state.raw_spans) > 4:
            score += 0.10

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "failed_span_count": feats.get("failed_span_count"),
            "error_span_ratio": feats.get("error_span_ratio"),
            "indicator": "Multiple microservices reporting propagation errors down call chain",
        }
