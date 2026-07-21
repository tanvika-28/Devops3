"""
MemoryLeakInjector: Gradually increases heap usage from 180MB to 3500MB over tick steps.
"""
from typing import Dict, Any
from app_simulator.failure_injectors.base_injector import BaseInjector

class MemoryLeakInjector(BaseInjector):
    mode_name = "MEMORY_LEAK"
    BASE_HEAP = 180.0
    GROWTH_RATE = 85.0  # MB per 2s step for quick demo progression
    MAX_HEAP = 3800.0

    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        heap = min(self.BASE_HEAP + (self.GROWTH_RATE * step), self.MAX_HEAP)
        mem_util = round(heap / self.MAX_HEAP, 4)
        gc_pause = round(min(12.0 + (step * 4.5), 650.0), 2)
        latency = round(45.0 + (step * 3.2), 2)

        service_state["heap_mb"] = heap
        service_state["memory_utilization"] = mem_util
        service_state["gc_pause_p99"] = gc_pause
        service_state["p99_latency"] = latency
        service_state["failing_service"] = "payment-svc"

        if mem_util > 0.85:
            service_state["log_message"] = f"ERROR: java.lang.OutOfMemoryError: Java heap space ({heap:.1f}MB / {self.MAX_HEAP:.1f}MB)"
            service_state["log_level"] = "ERROR"
        elif mem_util > 0.65:
            service_state["log_message"] = f"WARNING: Heap usage approaching critical threshold ({heap:.1f}MB / {self.MAX_HEAP:.1f}MB)"
            service_state["log_level"] = "WARN"

        return service_state
