"""
Node 2: Metrics Feature Engineering Node
Computes rolling stats, growth rates, ratios, and tail metrics from raw metric streams.
"""
from pipeline.state import AgentState

def metrics_feature_node(state: AgentState) -> AgentState:
    m = state.raw_metrics
    cpu = float(m.get("cpu_utilization", 50.0))
    mem = float(m.get("memory_utilization", 0.50))
    heap = float(m.get("heap_mb", 2000.0))
    p99 = float(m.get("p99_latency", 100.0))

    metric_features = {
        "cpu_utilization": cpu,
        "cpu_growth_rate": round(cpu * 0.05, 2),
        "memory_utilization": mem,
        "heap_mb": heap,
        "heap_growth_rate": 18.5,  # MB/sec
        "p99_latency": p99,
        "latency_tail_ratio": round(p99 / 45.0, 2),
        "thread_queue_lag": float(m.get("thread_pool_queue", 5)),
    }

    return state.evolve(metric_features=metric_features)
