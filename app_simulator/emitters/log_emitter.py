"""
Log, Trace, and Alert Emitters for synthetic telemetry generation.
"""
import uuid
from typing import Dict, Any, List

class LogEmitter:
    @staticmethod
    def emit(state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "level": state.get("log_level", "INFO"),
            "message": state.get("log_message", "Service heartbeat check passed OK"),
            "novel_template": bool(state.get("novel_template_flag", False)),
            "service": state.get("failing_service", "order-svc"),
        }

class TraceEmitter:
    @staticmethod
    def emit(state: Dict[str, Any]) -> Dict[str, Any]:
        trace_id = uuid.uuid4().hex[:16]
        failing_svc = state.get("failing_service", "payment-svc")
        failed_count = int(state.get("failed_span_count", 0))

        spans = [
            {"span_id": "s1", "parent": None, "service": "frontend", "duration_ms": 15, "status": "OK"},
            {"span_id": "s2", "parent": "s1", "service": "api-gateway", "duration_ms": 25, "status": "OK"},
            {"span_id": "s3", "parent": "s2", "service": "order-svc", "duration_ms": 35, "status": "OK"},
            {"span_id": "s4", "parent": "s3", "service": "payment-svc", "duration_ms": int(state.get("p99_latency", 65)), "status": "FAIL" if failing_svc == "payment-svc" and failed_count > 0 else "OK"},
            {"span_id": "s5", "parent": "s4", "service": "redis-cache", "duration_ms": 10, "status": "FAIL" if failing_svc == "redis-cache" and failed_count > 0 else "OK"},
            {"span_id": "s6", "parent": "s4", "service": "database", "duration_ms": int(state.get("db_connection_wait_ms", 20)), "status": "SLOW" if state.get("db_connection_wait_ms", 0) > 200 else "OK"},
        ]
        return {"trace_id": trace_id, "spans": spans}

class AlertEmitter:
    @staticmethod
    def emit(metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        alerts = []
        if metrics.get("memory_utilization", 0) > 0.80:
            alerts.append({"name": "HighMemoryUsage", "severity": "WARNING", "target": "payment-svc"})
        if metrics.get("cpu_utilization", 0) > 85.0:
            alerts.append({"name": "HighCPUUtilization", "severity": "CRITICAL", "target": "order-svc"})
        return alerts
