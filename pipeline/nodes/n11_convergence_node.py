"""
Node 11: convergence_node
Routes to mode-specific TTF/prediction module and standardizes predictions into uniform schema.
"""
from typing import Dict, Any, Callable
from pipeline.state import AgentState
from pipeline.nodes.mode_predictions.p01_memory_leak import predict_memory_leak
from pipeline.nodes.mode_predictions.p02_cpu_saturation import predict_cpu_saturation
from pipeline.nodes.mode_predictions.p03_latency_spike import predict_latency_spike
from pipeline.nodes.mode_predictions.p04_error_storm import predict_error_storm
from pipeline.nodes.mode_predictions.p05_db_slowdown_cache_stampede import predict_db_slowdown_cache_stampede
from pipeline.nodes.mode_predictions.p06_queue_backup import predict_queue_backup
from pipeline.nodes.mode_predictions.p07_dependency_timeout import predict_dependency_timeout
from pipeline.nodes.mode_predictions.p08_bad_deploy import predict_bad_deploy
from pipeline.nodes.mode_predictions.p09_retry_storm import predict_retry_storm
from pipeline.nodes.mode_predictions.p10_disk_io_saturation import predict_disk_io_saturation
from pipeline.nodes.mode_predictions.p11_cascading_failure import predict_cascading_failure
from pipeline.nodes.mode_predictions.p12_unknown import predict_unknown
from pipeline.nodes.mode_predictions.p13_none import predict_none

PREDICTOR_MAP: Dict[str, Callable[[AgentState], Dict[str, Any]]] = {
    "MEMORY_LEAK": predict_memory_leak,
    "CPU_SATURATION": predict_cpu_saturation,
    "LATENCY_SPIKE": predict_latency_spike,
    "ERROR_STORM": predict_error_storm,
    "DB_SLOWDOWN_CACHE_STAMPEDE": predict_db_slowdown_cache_stampede,
    "QUEUE_BACKUP": predict_queue_backup,
    "DEPENDENCY_TIMEOUT": predict_dependency_timeout,
    "BAD_DEPLOY": predict_bad_deploy,
    "RETRY_STORM": predict_retry_storm,
    "DISK_IO_SATURATION": predict_disk_io_saturation,
    "CASCADING_FAILURE": predict_cascading_failure,
    "UNKNOWN": predict_unknown,
    "NONE": predict_none,
}

def convergence_node(state: AgentState) -> AgentState:
    """Invokes mode predictor and populates TTF & failure probability fields."""
    mode = state.predicted_failure_mode
    predictor = PREDICTOR_MAP.get(mode, predict_unknown)
    res = predictor(state)

    return state.evolve(
        mode_predictions=res,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )
