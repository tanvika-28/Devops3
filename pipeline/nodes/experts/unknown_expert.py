"""
UnknownExpert Agent: Evaluates UNKNOWN failure signals (High entropy, anomalous pattern).
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class UnknownExpert(BaseExpert):
    mode_name = "UNKNOWN"

    def evaluate(self, state: AgentState) -> float:
        entropy = 0.0
        if state.classifier_output:
            entropy = state.classifier_output.entropy

        score = 0.0
        if entropy > 2.2:
            score += 0.50
        if entropy > 2.8:
            score += 0.40

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        entropy = state.classifier_output.entropy if state.classifier_output else 0.0
        return {
            "mode": self.mode_name,
            "entropy": entropy,
            "indicator": "High classifier entropy indicates unrecognized anomaly pattern",
        }
