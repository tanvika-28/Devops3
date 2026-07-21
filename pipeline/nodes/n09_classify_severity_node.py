"""
Node 09: classify_severity_node
Evaluates deterministic rules to assign preliminary severity label (P1 / P2 / P3 / P4).
"""
from pipeline.state import AgentState

def classify_severity_node(state: AgentState) -> AgentState:
    """Evaluates metrics, blast radius, and failure mode to assign preliminary severity."""
    mode = state.predicted_failure_mode
    conf = state.prediction_confidence
    blast = state.blast_size
    feats = state.classifier_input or {}

    cpu = feats.get("cpu_utilization", 0)
    mem = feats.get("memory_utilization", 0)
    lat = feats.get("p99_latency", 0)

    severity = "P4"
    reason = "Normal system operation metrics"

    if mode == "NONE":
        return state.evolve(preliminary_severity="P4", severity="P4", severity_reason=reason)

    # Rule 1: P1 Critical
    if mode == "CASCADING_FAILURE" or blast >= 2 or (mode == "MEMORY_LEAK" and mem > 0.88) or (mode == "CPU_SATURATION" and lat > 800):
        severity = "P1"
        reason = f"Critical multi-service failure or severe capacity exhaustion ({mode})"

    # Rule 2: P2 High
    elif mode in ("MEMORY_LEAK", "CPU_SATURATION", "DB_SLOWDOWN_CACHE_STAMPEDE", "BAD_DEPLOY") or lat > 400 or mem > 0.75 or cpu > 85:
        severity = "P2"
        reason = f"High severity degradation affecting core service throughput ({mode})"

    # Rule 3: P3 Medium
    elif mode in ("RETRY_STORM", "QUEUE_BACKUP", "LATENCY_SPIKE", "ERROR_STORM", "DISK_IO_SATURATION") or conf >= 0.60:
        severity = "P3"
        reason = f"Moderate anomaly detected by expert consensus ({mode})"

    # Rule 4: P4 Low
    else:
        severity = "P4"
        reason = f"Low severity metric threshold anomaly ({mode})"

    return state.evolve(
        preliminary_severity=severity,
        severity=severity,
        severity_reason=reason
    )
