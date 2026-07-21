"""
ErrorStormExpert Agent: Evaluates ERROR_STORM signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class ErrorStormExpert(BaseExpert):
    mode_name = "ERROR_STORM"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        err_ratio = feats.get("error_span_ratio", 0)
        log_sev = feats.get("log_severity_score", 1)

        score = 0.0
        if err_ratio > 0.25:
            score += 0.45
        if err_ratio > 0.50:
            score += 0.35
        if log_sev >= 3:
            score += 0.20

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "error_span_ratio": feats.get("error_span_ratio"),
            "log_severity_score": feats.get("log_severity_score"),
            "indicator": "High density of application exceptions throwing 5xx responses",
        }
