"""
CpuSaturationInjector: Saturates CPU utilization and worker thread queues.
"""
from typing import Dict, Any
from app_simulator.failure_injectors.base_injector import BaseInjector

class CpuSaturationInjector(BaseInjector):
    mode_name = "CPU_SATURATION"

    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        cpu = min(35.0 + (step * 2.8), 98.5)
        queue = int(min(step * 8, 350))
        latency = round(45.0 + (step * 5.0), 2)

        service_state["cpu_utilization"] = cpu
        service_state["thread_pool_queue"] = queue
        service_state["p99_latency"] = latency
        service_state["failing_service"] = "order-svc"

        if cpu > 85.0:
            service_state["log_message"] = f"CRITICAL: Thread pool worker exhaustion. {queue} requests queued"
            service_state["log_level"] = "ERROR"

        return service_state
