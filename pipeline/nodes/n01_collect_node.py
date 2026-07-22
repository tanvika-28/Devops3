"""
Node 1: Collect Node (Telemetry Ingestion)
Ingests and normalizes raw telemetry (metrics, logs, traces) from Redis/sources.
"""
import time
from typing import Dict, Any
from pipeline.state import AgentState

_telemetry_queue = []

def push_telemetry_bundle(bundle: Dict[str, Any]):
    _telemetry_queue.append(bundle)

def collect_node(state: AgentState) -> AgentState:
    if _telemetry_queue:
        bundle = _telemetry_queue.pop(0)
        return state.evolve(
            episode_id=bundle.get("episode_id", "ep-demo-001"),
            elapsed_s=bundle.get("elapsed_s", 0.0),
            collected_at=time.time(),
            raw_metrics=bundle.get("metrics", {}),
            raw_log=bundle.get("log", {}),
            raw_spans=bundle.get("traces", {}).get("spans", []),
            raw_alerts=bundle.get("alerts", [])
        )

    raw_metrics = state.raw_metrics or {
        "cpu_utilization": 84.5,
        "memory_utilization": 0.78,
        "heap_mb": 3248.0,
        "gc_pause_p99": 145.0,
        "p99_latency": 480.0,
        "thread_pool_queue": 18,
    }
    raw_log = state.raw_log or {
        "level": "ERROR",
        "message": "Heap allocation approaching 85% limit in payment-svc",
        "service": "payment-svc",
        "novel_template": True
    }
    raw_spans = state.raw_spans or [
        {"span_id": "s1", "service": "frontend", "duration_ms": 15, "status": "OK"},
        {"span_id": "s2", "service": "api-gateway", "duration_ms": 25, "status": "OK"},
        {"span_id": "s3", "service": "order-svc", "duration_ms": 35, "status": "OK"},
        {"span_id": "s4", "service": "payment-svc", "duration_ms": 1840, "status": "FAIL"},
    ]

    return state.evolve(
        collected_at=time.time(),
        raw_metrics=raw_metrics,
        raw_log=raw_log,
        raw_spans=raw_spans
    )

