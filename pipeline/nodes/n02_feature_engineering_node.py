"""
Node 02: feature_engineering_node
Transforms raw telemetry metrics, logs, and traces into an engineered feature vector.
"""
from collections import deque
from pipeline.state import AgentState

# Rolling history for trend computations (growth rates, slopes)
HISTORY_BUFFER = deque(maxlen=30)

def feature_engineering_node(state: AgentState) -> AgentState:
    """Computes engineered feature vector from raw telemetry."""
    metrics = state.raw_metrics or {}
    log = state.raw_log or {}
    spans = state.raw_spans or []

    feats = {}

    # 1. Base Metrics
    feats["cpu_utilization"] = float(metrics.get("cpu_utilization", 0.0))
    feats["memory_utilization"] = float(metrics.get("memory_utilization", 0.0))
    feats["heap_mb"] = float(metrics.get("heap_mb", 0.0))
    feats["gc_pause_p99"] = float(metrics.get("gc_pause_p99", 0.0))
    feats["p99_latency"] = float(metrics.get("p99_latency", 0.0))
    feats["p50_latency"] = float(metrics.get("p50_latency", 1.0))
    feats["thread_pool_queue"] = float(metrics.get("thread_pool_queue", 0.0))
    feats["db_connection_wait_ms"] = float(metrics.get("db_connection_wait_ms", 0.0))
    feats["cache_hit_rate"] = float(metrics.get("cache_hit_rate", 1.0))
    feats["retry_rate"] = float(metrics.get("retry_rate", 0.0))
    feats["disk_io_utilization"] = float(metrics.get("disk_io_utilization", 0.0))

    # 2. Tail Ratios & Derived Indicators
    p50 = max(feats["p50_latency"], 1.0)
    feats["tail_latency_ratio"] = feats["p99_latency"] / p50
    feats["cpu_mem_ratio"] = feats["cpu_utilization"] / max(feats["memory_utilization"], 0.01)

    # 3. Log Features
    log_level = str(log.get("level", "INFO")).upper()
    level_map = {"INFO": 1, "WARN": 2, "WARNING": 2, "ERROR": 3, "CRITICAL": 4}
    feats["log_severity_score"] = level_map.get(log_level, 1)
    feats["novel_template_flag"] = 1.0 if log.get("novel_template", False) else 0.0

    # 4. Trace Features
    feats["span_count"] = float(len(spans))
    failed_spans = sum(1 for s in spans if s.get("status") in ("ERROR", "FAIL"))
    feats["failed_span_count"] = float(failed_spans)
    feats["error_span_ratio"] = failed_spans / max(len(spans), 1)

    # 5. History / Trend Computation
    HISTORY_BUFFER.append(feats)
    if len(HISTORY_BUFFER) >= 5:
        prev = HISTORY_BUFFER[-5]
        feats["cpu_growth_rate"] = feats["cpu_utilization"] - prev.get("cpu_utilization", 0.0)
        feats["heap_growth_rate"] = feats["heap_mb"] - prev.get("heap_mb", 0.0)
        feats["latency_growth_rate"] = feats["p99_latency"] - prev.get("p99_latency", 0.0)
    else:
        feats["cpu_growth_rate"] = 0.0
        feats["heap_growth_rate"] = 0.0
        feats["latency_growth_rate"] = 0.0

    return state.evolve(
        classifier_input=feats,
        metric_features=feats,
        log_features={"target_service": log.get("service", "payment-svc")},
        trace_features={"failed_span_count": feats.get("failed_span_count", 0.0)}
    )

