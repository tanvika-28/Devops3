"""
Node 5: Feature Fusion Node
Fuses metric_features, log_features, and trace_features into a unified feature vector.
"""
from pipeline.state import AgentState

def feature_fusion_node(state: AgentState) -> AgentState:
    feature_vector = {}
    feature_vector.update(state.metric_features)
    for k, v in state.log_features.items():
        if isinstance(v, (int, float)):
            feature_vector[f"log_{k}"] = float(v)
    for k, v in state.trace_features.items():
        if isinstance(v, (int, float)):
            feature_vector[f"trace_{k}"] = float(v)

    return state.evolve(
        feature_vector=feature_vector,
        classifier_input=feature_vector
    )
