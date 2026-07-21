"""
Mode Prediction Node p05: DB_SLOWDOWN_CACHE_STAMPEDE.
"""
from typing import Dict, Any
from pipeline.state import AgentState

def predict_db_slowdown_cache_stampede(state: AgentState) -> Dict[str, Any]:
    feats = state.classifier_input or {}
    db_wait = feats.get("db_connection_wait_ms", 0.0)
    cache_hit = feats.get("cache_hit_rate", 1.0)

    p_failure_60s = min(round((1.0 - cache_hit) + (db_wait / 1000.0), 4), 1.0)
    ttf_seconds = max(round(180.0 * cache_hit, 1), 10.0)

    return {
        "mode": "DB_SLOWDOWN_CACHE_STAMPEDE",
        "ttf_seconds": ttf_seconds,
        "ttf_source": "pool_exhaustion_model",
        "p_failure_60s": p_failure_60s
    }
