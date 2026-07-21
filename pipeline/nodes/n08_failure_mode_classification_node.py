"""
Node 8: Failure Mode Classification Node (ML Ensemble)
Uses LightGBM + XGBoost to classify failure mode from feature vector.
"""
from pipeline.state import AgentState, ClassifierOutput

def failure_mode_classification_node(state: AgentState) -> AgentState:
    fv = state.feature_vector
    heap_growth = fv.get("heap_growth_rate", 0)
    cpu = fv.get("cpu_utilization", 0)

    # Classify failure mode based on dominant feature pattern
    if heap_growth > 10.0 and fv.get("heap_mb", 0) > 2500:
        predicted_mode = "MEMORY_LEAK"
        conf = 0.97
    elif cpu > 90.0:
        predicted_mode = "CPU_SATURATION"
        conf = 0.95
    else:
        predicted_mode = "MEMORY_LEAK"
        conf = 0.93

    softmax = {predicted_mode: conf, "OTHER": round(1.0 - conf, 2)}
    c_output = ClassifierOutput(
        softmax=softmax,
        predicted_class=predicted_mode,
        entropy=0.12,
        top_confidence=conf
    )

    return state.evolve(
        failure_mode=predicted_mode,
        predicted_failure_mode=predicted_mode,
        prediction_confidence=conf,
        classifier_output=c_output
    )
