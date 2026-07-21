"""
DbCacheExpert Agent: Evaluates DB_SLOWDOWN_CACHE_STAMPEDE signals.
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class DbCacheExpert(BaseExpert):
    mode_name = "DB_SLOWDOWN_CACHE_STAMPEDE"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        db_wait = feats.get("db_connection_wait_ms", 0)
        cache_hit = feats.get("cache_hit_rate", 1.0)
        lat = feats.get("p99_latency", 0)

        score = 0.0
        if db_wait > 200:
            score += 0.35
        if cache_hit < 0.50:
            score += 0.35
        if cache_hit < 0.20:
            score += 0.20
        if lat > 400:
            score += 0.15

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "db_connection_wait_ms": feats.get("db_connection_wait_ms"),
            "cache_hit_rate": feats.get("cache_hit_rate"),
            "indicator": "Cache miss storm resulting in database connection pool saturation",
        }
