"""
CascadingFailureInjector: Propagates failures down the dependency tree.
"""
from typing import Dict, Any
from app_simulator.failure_injectors.base_injector import BaseInjector

class CascadingFailureInjector(BaseInjector):
    mode_name = "CASCADING_FAILURE"

    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        failed_spans = min(1 + (step // 3), 5)
        error_ratio = min(0.15 + (step * 0.05), 0.85)

        service_state["failed_span_count"] = failed_spans
        service_state["error_span_ratio"] = error_ratio
        service_state["p99_latency"] = min(200.0 + (step * 25.0), 1200.0)
        service_state["failing_service"] = "redis-cache"
        service_state["log_message"] = f"CRITICAL: Cascading dependency timeout across {failed_spans} microservices"
        service_state["log_level"] = "CRITICAL"
        return service_state
