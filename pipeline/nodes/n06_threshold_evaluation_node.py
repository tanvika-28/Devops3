"""
Node 6: Threshold Evaluation Node
Evaluates feature vector against warning & critical thresholds.
"""
from pipeline.state import AgentState

def threshold_evaluation_node(state: AgentState) -> AgentState:
    fv = state.feature_vector
    heap = fv.get("heap_mb", 0)
    cpu = fv.get("cpu_utilization", 0)
    p99 = fv.get("p99_latency", 0)

    status = {
        "heap_mb": "CRITICAL" if heap > 3000 else "WARNING" if heap > 2500 else "NORMAL",
        "cpu_utilization": "WARNING" if cpu > 80 else "NORMAL",
        "p99_latency": "WARNING" if p99 > 500 else "NORMAL",
    }

    return state.evolve(threshold_status=status)
