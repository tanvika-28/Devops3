"""
CacheStampedeInjector: Flushes Redis key cache causing database connection pool saturation.
"""
from typing import Dict, Any
from app_simulator.failure_injectors.base_injector import BaseInjector

class CacheStampedeInjector(BaseInjector):
    mode_name = "CACHE_STAMPEDE"

    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        cache_hit = max(0.98 - (step * 0.04), 0.12)
        db_wait = min(15.0 + (step * 18.0), 450.0)

        service_state["cache_hit_rate"] = cache_hit
        service_state["db_connection_wait_ms"] = db_wait
        service_state["failing_service"] = "redis-cache"
        service_state["log_message"] = f"WARN: Cache miss storm detected. DB connection pool wait={db_wait}ms"
        service_state["log_level"] = "WARN" if cache_hit > 0.4 else "ERROR"
        return service_state
