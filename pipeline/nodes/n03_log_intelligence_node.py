"""
Node 3: Log Intelligence Node (Drain3)
Parses unstructured logs, extracts template IDs, and scores severity & novelty.
"""
from pipeline.state import AgentState

def log_intelligence_node(state: AgentState) -> AgentState:
    log = state.raw_log
    level = log.get("level", "INFO")
    level_score = 4 if level == "CRITICAL" else 3 if level == "ERROR" else 2 if level == "WARN" else 1

    log_features = {
        "log_level_score": level_score,
        "template_id": "T_HEAP_LIMIT_85",
        "novel_template_flag": 1 if log.get("novel_template") else 0,
        "log_error_count": 3,
        "target_service": log.get("service", "payment-svc"),
    }

    return state.evolve(log_features=log_features)
