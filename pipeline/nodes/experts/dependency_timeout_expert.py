"""
DependencyTimeoutExpert Agent: Evaluates DEPENDENCY_TIMEOUT signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class DependencyTimeoutExpert(BaseExpert):
    mode_name = "DEPENDENCY_TIMEOUT"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        lat = feats.get("p99_latency", 0)
        failed_spans = feats.get("failed_span_count", 0)

        score = 0.0
        if lat > 600:
            score += 0.40
        if failed_spans > 0:
            score += 0.35
        if feats.get("db_connection_wait_ms", 0) > 400:
            score += 0.25

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "p99_latency": feats.get("p99_latency"),
            "failed_span_count": feats.get("failed_span_count"),
            "indicator": "Downstream HTTP/gRPC dependency requests timing out",
        }
