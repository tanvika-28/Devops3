"""
Node 03: classifier_node
Runs ML ensemble (or heuristic fallback) to compute softmax probabilities across 13 failure modes.
"""
import math
from pipeline.state import AgentState, ClassifierOutput

FAILURE_MODES = [
    "MEMORY_LEAK",
    "CPU_SATURATION",
    "LATENCY_SPIKE",
    "ERROR_STORM",
    "DB_SLOWDOWN_CACHE_STAMPEDE",
    "QUEUE_BACKUP",
    "DEPENDENCY_TIMEOUT",
    "BAD_DEPLOY",
    "RETRY_STORM",
    "DISK_IO_SATURATION",
    "CASCADING_FAILURE",
    "UNKNOWN",
    "NONE"
]

def classifier_node(state: AgentState) -> AgentState:
    """Computes softmax probability vector for failure modes."""
    feats = state.classifier_input or {}

    raw_scores = {mode: 0.1 for mode in FAILURE_MODES}

    # Dynamic heuristic weighting based on engineered feature signals
    cpu = feats.get("cpu_utilization", 0)
    mem = feats.get("memory_utilization", 0)
    heap_growth = feats.get("heap_growth_rate", 0)
    lat = feats.get("p99_latency", 0)
    err_ratio = feats.get("error_span_ratio", 0)
    retry = feats.get("retry_rate", 0)
    db_wait = feats.get("db_connection_wait_ms", 0)
    cache_hit = feats.get("cache_hit_rate", 1.0)
    novel_log = feats.get("novel_template_flag", 0)

    if mem > 0.75 or heap_growth > 20:
        raw_scores["MEMORY_LEAK"] += 3.5 + (mem * 2.0)

    if cpu > 80:
        raw_scores["CPU_SATURATION"] += 3.5 + (cpu * 0.04)

    if lat > 400:
        raw_scores["LATENCY_SPIKE"] += 2.5

    if err_ratio > 0.3 or novel_log > 0:
        raw_scores["ERROR_STORM"] += 3.0

    if db_wait > 300 or cache_hit < 0.4:
        raw_scores["DB_SLOWDOWN_CACHE_STAMPEDE"] += 3.5

    if retry > 0.25:
        raw_scores["RETRY_STORM"] += 3.0

    if novel_log > 0 and err_ratio > 0.2:
        raw_scores["BAD_DEPLOY"] += 3.2

    if feats.get("failed_span_count", 0) > 3 and lat > 600:
        raw_scores["CASCADING_FAILURE"] += 3.8

    if all(raw_scores[m] <= 0.5 for m in FAILURE_MODES if m != "NONE"):
        raw_scores["NONE"] += 4.0

    # Calculate Softmax
    max_score = max(raw_scores.values())
    exp_scores = {k: math.exp(v - max_score) for k, v in raw_scores.items()}
    total_exp = sum(exp_scores.values())
    softmax = {k: round(v / total_exp, 4) for k, v in exp_scores.items()}

    sorted_modes = sorted(softmax.items(), key=lambda x: -x[1])
    top_class, top_conf = sorted_modes[0]

    # Calculate Entropy
    entropy = -sum(p * math.log2(p) for p in softmax.values() if p > 0)

    output = ClassifierOutput(
        softmax=softmax,
        predicted_class=top_class,
        entropy=round(entropy, 4),
        top_confidence=top_conf
    )

    return state.evolve(classifier_output=output)
