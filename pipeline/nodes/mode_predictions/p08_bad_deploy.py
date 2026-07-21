"""
Mode Prediction Node p08: BAD_DEPLOY.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_bad_deploy(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    novel = feats.get("novel_template_flag", 0.0)
    p_failure_60s = 0.85 if novel > 0 else 0.20
    ttf_seconds = 15.0 if novel > 0 else 180.0

    return {
        "mode": "BAD_DEPLOY",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "post_deploy_anomaly_window",
        "p_failure_60s": p_failure_60s
    }
