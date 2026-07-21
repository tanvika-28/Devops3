"""
RetryExpert Agent: Evaluates RETRY_STORM signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class RetryExpert(BaseExpert):
    mode_name = "RETRY_STORM"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        retry = feats.get("retry_rate", 0)
        cpu = feats.get("cpu_utilization", 0)

        score = 0.0
        if retry > 0.15:
            score += 0.40
        if retry > 0.30:
            score += 0.45
        if cpu > 70:
            score += 0.15

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "retry_rate": feats.get("retry_rate"),
            "indicator": "Exponential client request retry storm overwhelming downstream services",
        }
