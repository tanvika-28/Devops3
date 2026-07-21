"""
BadDeployExpert Agent: Evaluates BAD_DEPLOY signals (Novel log templates, instant error spikes).
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class BadDeployExpert(BaseExpert):
    mode_name = "BAD_DEPLOY"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        novel = feats.get("novel_template_flag", 0)
        err_ratio = feats.get("error_span_ratio", 0)
        log_sev = feats.get("log_severity_score", 1)

        score = 0.0
        if novel > 0:
            score += 0.50
        if err_ratio > 0.20:
            score += 0.30
        if log_sev >= 3:
            score += 0.20

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "novel_template_flag": feats.get("novel_template_flag"),
            "error_span_ratio": feats.get("error_span_ratio"),
            "indicator": "Unseen exception pattern detected immediately following service deployment",
        }
