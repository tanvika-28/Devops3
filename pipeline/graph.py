"""
LangGraph Workflow graph definition and execution pipeline for AgentOps.
Conforms exactly to the slide-based flowchart architecture:
1. collect_node
2. Feature_engineering_node
3. Severity_node (severity_initial_node)
4. CLASSIFIER NODE
5. Summarization: Tumbling Mode
6. conditional edge on argmax(posterior state) -> 7 paths:
   - none_path
   - memory_leak_path
   - uniform_degradation_path
   - data_layer_path
   - bad_deploy_path
   - propagation_path
   - low_confidence_path
7. CONVERGENCE NODE (standard convergence + dependency graph + incident creation)
8. severity_update
9. reliability_node
10. human_gate
11. NOTIFY NODE (notifications + remediation/runbooks + learning feedback)
"""
from typing import Dict, Any, Callable
from pipeline.state import AgentState

# Core nodes
from pipeline.nodes.n01_collect_node import collect_node
from pipeline.nodes.n02_feature_engineering_node import feature_engineering_node
from pipeline.nodes.n06_threshold_evaluation_node import threshold_evaluation_node
from pipeline.nodes.n07_initial_severity_node import initial_severity_node
from pipeline.nodes.n03_classifier_node import classifier_node
from pipeline.nodes.n04_tumbling_window_node import tumbling_window_node
from pipeline.nodes.n11_convergence_node import convergence_node
from pipeline.nodes.n11_severity_update_node import severity_update_node
from pipeline.nodes.n14_reliability_node import reliability_node
from pipeline.nodes.n15_human_gate_node import human_gate_node
from pipeline.nodes.n16_notify_node import notify_node
from pipeline.nodes.n13_remediation_node import remediation_node
from pipeline.nodes.n17_learn_node import learn_node
from pipeline.nodes.n07_dependency_graph_node import dependency_graph_node
from pipeline.nodes.n10_create_incident_node import create_incident_node

# Mode predictors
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

# --- Logical Grouping Wrappers ---

def severity_initial_node(state: AgentState) -> AgentState:
    """Pre-classifier Severity_node: evaluates thresholds and computes initial base severity."""
    # Synchronize feature_vector with classifier_input for initial severity thresholds to evaluate correctly
    if not state.feature_vector and state.classifier_input:
        state = state.evolve(feature_vector=state.classifier_input)
    state = threshold_evaluation_node(state)
    state = initial_severity_node(state)
    return state

# --- Path Nodes (Slide 1 Branches) ---

def none_path_node(state: AgentState) -> AgentState:
    """NONE path: No prediction needed. Emits common schema directly."""
    res = predict_none(state)
    return state.evolve(
        predicted_failure_mode="NONE",
        prediction_confidence=1.0,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def memory_leak_path_node(state: AgentState) -> AgentState:
    """MEMORY_LEAK path: heap growth linear extrapolation to OOM limit."""
    res = predict_memory_leak(state)
    return state.evolve(
        predicted_failure_mode="MEMORY_LEAK",
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.95,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def uniform_degradation_path_node(state: AgentState) -> AgentState:
    """UNIFORM DEGRADATION path: CPU saturation / retry storm."""
    mode = state.dominant_state if state.dominant_state in ("CPU_SATURATION", "RETRY_STORM") else "CPU_SATURATION"
    predictor = predict_cpu_saturation if mode == "CPU_SATURATION" else predict_retry_storm
    res = predictor(state)
    return state.evolve(
        predicted_failure_mode=mode,
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.95,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def data_layer_path_node(state: AgentState) -> AgentState:
    """DATA LAYER path: DB slowdown, cache stampede, disk IO saturation."""
    mode = state.dominant_state if state.dominant_state in ("DB_SLOWDOWN_CACHE_STAMPEDE", "DISK_IO_SATURATION") else "DB_SLOWDOWN_CACHE_STAMPEDE"
    predictor = predict_db_slowdown_cache_stampede if mode == "DB_SLOWDOWN_CACHE_STAMPEDE" else predict_disk_io_saturation
    res = predictor(state)
    return state.evolve(
        predicted_failure_mode=mode,
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.95,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def bad_deploy_path_node(state: AgentState) -> AgentState:
    """BAD_DEPLOY path: rollback decision f(t) Weibull elapsed since deploy."""
    res = predict_bad_deploy(state)
    return state.evolve(
        predicted_failure_mode="BAD_DEPLOY",
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.95,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def propagation_path_node(state: AgentState) -> AgentState:
    """PROPAGATION path: cascading failure / dependency timeout."""
    mode = state.dominant_state if state.dominant_state in ("CASCADING_FAILURE", "DEPENDENCY_TIMEOUT") else "CASCADING_FAILURE"
    predictor = predict_cascading_failure if mode == "CASCADING_FAILURE" else predict_dependency_timeout
    res = predictor(state)
    return state.evolve(
        predicted_failure_mode=mode,
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.95,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

def low_confidence_path_node(state: AgentState) -> AgentState:
    """LOW-CONFIDENCE / UNRECOGNIZED path: latency spike, error storm, queue backup, unknown."""
    mode = state.dominant_state
    if mode == "LATENCY_SPIKE":
        predictor = predict_latency_spike
    elif mode == "ERROR_STORM":
        predictor = predict_error_storm
    elif mode == "QUEUE_BACKUP":
        predictor = predict_queue_backup
    else:
        mode = "UNKNOWN"
        predictor = predict_unknown
    res = predictor(state)
    return state.evolve(
        predicted_failure_mode=mode,
        prediction_confidence=state.classifier_output.top_confidence if state.classifier_output else 0.50,
        ttf_seconds=res.get("ttf_seconds"),
        ttf_source=res.get("ttf_source"),
        p_failure_60s=res.get("p_failure_60s")
    )

# --- Post-Convergence Logical Grouping Wrappers ---

def convergence_wrapper_node(state: AgentState) -> AgentState:
    """CONVERGENCE NODE: Merges paths into common schema, runs dependency root cause, and creates/saves incident."""
    # 1. Unify and standardize predictions (calls the underlying convergence_node logic)
    state = convergence_node(state)
    # 2. Run dependency graph node to set root cause service
    state = dependency_graph_node(state)
    # 3. Create incident node to set incident ID and save to database
    state = create_incident_node(state)
    return state

def notify_step_node(state: AgentState) -> AgentState:
    """NOTIFY NODE: selects remediation/runbook, dispatches notifications, logs outcome to learning_db."""
    # 1. Run remediation recommendation to select runbook/action
    state = remediation_node(state)
    # 2. Run notification node to dispatch pager/email alert
    state = notify_node(state)
    # 3. Run learn node to log incident metrics to offline DB
    state = learn_node(state)
    return state

# --- Sequential Pipeline Definition ---

PIPELINE_NODES = [
    collect_node,
    feature_engineering_node,
    severity_initial_node,
    classifier_node,
    tumbling_window_node,
    convergence_wrapper_node,
    severity_update_node,
    reliability_node,
    human_gate_node,
    notify_step_node,
]

def run_pipeline(initial_state: AgentState) -> AgentState:
    """Executes the new flowchart pipeline sequentially on AgentState."""
    state = initial_state
    
    # Step 1
    state = collect_node(state)
    # Step 2
    state = feature_engineering_node(state)
    # Step 3
    state = severity_initial_node(state)
    # Step 4
    state = classifier_node(state)
    # Step 5
    state = tumbling_window_node(state)
    
    # Step 6: Route to Path (Conditional Edge)
    dom = state.dominant_state
    if dom == "NONE":
        state = none_path_node(state)
    elif dom == "MEMORY_LEAK":
        state = memory_leak_path_node(state)
    elif dom in ("CPU_SATURATION", "RETRY_STORM"):
        state = uniform_degradation_path_node(state)
    elif dom in ("DB_SLOWDOWN_CACHE_STAMPEDE", "DISK_IO_SATURATION"):
        state = data_layer_path_node(state)
    elif dom == "BAD_DEPLOY":
        state = bad_deploy_path_node(state)
    elif dom in ("CASCADING_FAILURE", "DEPENDENCY_TIMEOUT"):
        state = propagation_path_node(state)
    else:
        state = low_confidence_path_node(state)
        
    # Step 7
    state = convergence_wrapper_node(state)
    # Step 8
    state = severity_update_node(state)
    # Step 9
    state = reliability_node(state)
    # Step 10
    state = human_gate_node(state)
    # Step 11
    state = notify_step_node(state)
    
    return state

# LangGraph StateGraph integration
try:
    from langgraph.graph import StateGraph, END

    workflow = StateGraph(AgentState)

    workflow.add_node("collect", collect_node)
    workflow.add_node("feature_engineering", feature_engineering_node)
    workflow.add_node("severity_initial", severity_initial_node)
    workflow.add_node("classifier", classifier_node)
    workflow.add_node("summarization", tumbling_window_node)
    
    # Path nodes
    workflow.add_node("none_path", none_path_node)
    workflow.add_node("memory_leak_path", memory_leak_path_node)
    workflow.add_node("uniform_degradation_path", uniform_degradation_path_node)
    workflow.add_node("data_layer_path", data_layer_path_node)
    workflow.add_node("bad_deploy_path", bad_deploy_path_node)
    workflow.add_node("propagation_path", propagation_path_node)
    workflow.add_node("low_confidence_path", low_confidence_path_node)
    
    workflow.add_node("convergence", convergence_wrapper_node)
    workflow.add_node("severity_update", severity_update_node)
    workflow.add_node("reliability", reliability_node)
    workflow.add_node("human_gate", human_gate_node)
    workflow.add_node("notify", notify_step_node)

    workflow.set_entry_point("collect")
    workflow.add_edge("collect", "feature_engineering")
    workflow.add_edge("feature_engineering", "severity_initial")
    workflow.add_edge("severity_initial", "classifier")
    workflow.add_edge("classifier", "summarization")

    def route_path(state: AgentState) -> str:
        dom = state.dominant_state
        if dom == "NONE":
            return "none_path"
        elif dom == "MEMORY_LEAK":
            return "memory_leak_path"
        elif dom in ("CPU_SATURATION", "RETRY_STORM"):
            return "uniform_degradation_path"
        elif dom in ("DB_SLOWDOWN_CACHE_STAMPEDE", "DISK_IO_SATURATION"):
            return "data_layer_path"
        elif dom == "BAD_DEPLOY":
            return "bad_deploy_path"
        elif dom in ("CASCADING_FAILURE", "DEPENDENCY_TIMEOUT"):
            return "propagation_path"
        else:
            return "low_confidence_path"

    workflow.add_conditional_edges(
        "summarization",
        route_path,
        {
            "none_path": "none_path",
            "memory_leak_path": "memory_leak_path",
            "uniform_degradation_path": "uniform_degradation_path",
            "data_layer_path": "data_layer_path",
            "bad_deploy_path": "bad_deploy_path",
            "propagation_path": "propagation_path",
            "low_confidence_path": "low_confidence_path",
        }
    )

    workflow.add_edge("none_path", "convergence")
    workflow.add_edge("memory_leak_path", "convergence")
    workflow.add_edge("uniform_degradation_path", "convergence")
    workflow.add_edge("data_layer_path", "convergence")
    workflow.add_edge("bad_deploy_path", "convergence")
    workflow.add_edge("propagation_path", "convergence")
    workflow.add_edge("low_confidence_path", "convergence")

    workflow.add_edge("convergence", "severity_update")
    workflow.add_edge("severity_update", "reliability")
    workflow.add_edge("reliability", "human_gate")
    workflow.add_edge("human_gate", "notify")
    workflow.add_edge("notify", END)

    app_graph = workflow.compile()
except Exception:
    app_graph = None
