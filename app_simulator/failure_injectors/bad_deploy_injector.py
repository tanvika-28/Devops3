"""
BadDeployInjector: Triggers novel exception template and instant error rate spike.
"""
from typing import Dict, Any
from app_simulator.failure_injectors.base_injector import BaseInjector

class BadDeployInjector(BaseInjector):
    mode_name = "BAD_DEPLOY"

    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        service_state["novel_template_flag"] = 1.0
        service_state["error_span_ratio"] = min(0.05 + (step * 0.08), 0.75)
        service_state["log_message"] = "ERROR: NullPointerDereference in PaymentGatewayV2.processTransaction()"
        service_state["log_level"] = "CRITICAL"
        service_state["failing_service"] = "payment-svc"
        return service_state
