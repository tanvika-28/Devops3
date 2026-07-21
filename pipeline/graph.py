"""
LangGraph Workflow graph definition and execution pipeline for AgentOps (20-Node Architecture).
Wires all 20 pipeline nodes in order matching the official AIOPS Architecture:
1. collect -> 2. metrics_feature -> 3. log_intelligence -> 4. trace_intelligence -> 5. feature_fusion
 -> 6. threshold_evaluation -> 7. initial_severity -> 8. failure_mode_classification -> 9. forecast_router
 -> 10. forecast -> 11. severity_update -> 12. root_cause_diagnosis -> 13. reliability_analysis
 -> 14. remediation_recommendation -> 15. decision_validation -> 16. human_approval -> 17. notification
 -> 18. incident_summary -> 19. feedback_collection -> 20. retraining_knowledge -> END
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.n01_collect_node import collect_node
from pipeline.nodes.n02_metrics_feature_node import metrics_feature_node
from pipeline.nodes.n03_log_intelligence_node import log_intelligence_node
from pipeline.nodes.n04_trace_intelligence_node import trace_intelligence_node
from pipeline.nodes.n05_feature_fusion_node import feature_fusion_node
from pipeline.nodes.n06_threshold_evaluation_node import threshold_evaluation_node
from pipeline.nodes.n07_initial_severity_node import initial_severity_node
from pipeline.nodes.n08_failure_mode_classification_node import failure_mode_classification_node
from pipeline.nodes.n09_forecast_router_node import forecast_router_node
from pipeline.nodes.n10_forecast_node import forecast_node
from pipeline.nodes.n11_severity_update_node import severity_update_node
from pipeline.nodes.n12_root_cause_diagnosis_node import root_cause_diagnosis_node
from pipeline.nodes.n13_reliability_analysis_node import reliability_analysis_node
from pipeline.nodes.n14_remediation_recommendation_node import remediation_recommendation_node
from pipeline.nodes.n15_decision_validation_node import decision_validation_node
from pipeline.nodes.n16_human_approval_node import human_approval_node
from pipeline.nodes.n17_notification_node import notification_node
from pipeline.nodes.n18_incident_summary_node import incident_summary_node
from pipeline.nodes.n19_feedback_collection_node import feedback_collection_node
from pipeline.nodes.n20_retraining_knowledge_node import retraining_knowledge_node

PIPELINE_NODES = [
    collect_node,
    metrics_feature_node,
    log_intelligence_node,
    trace_intelligence_node,
    feature_fusion_node,
    threshold_evaluation_node,
    initial_severity_node,
    failure_mode_classification_node,
    forecast_router_node,
    forecast_node,
    severity_update_node,
    root_cause_diagnosis_node,
    reliability_analysis_node,
    remediation_recommendation_node,
    decision_validation_node,
    human_approval_node,
    notification_node,
    incident_summary_node,
    feedback_collection_node,
    retraining_knowledge_node,
]

def run_pipeline(initial_state: AgentState) -> AgentState:
    """Executes the full 20-node pipeline sequentially on AgentState."""
    state = initial_state
    for node in PIPELINE_NODES:
        state = node(state)
    return state

# LangGraph StateGraph integration
try:
    from langgraph.graph import StateGraph, END

    workflow = StateGraph(AgentState)

    workflow.add_node("collect", collect_node)
    workflow.add_node("metrics_feature", metrics_feature_node)
    workflow.add_node("log_intelligence", log_intelligence_node)
    workflow.add_node("trace_intelligence", trace_intelligence_node)
    workflow.add_node("feature_fusion", feature_fusion_node)
    workflow.add_node("threshold_evaluation", threshold_evaluation_node)
    workflow.add_node("initial_severity", initial_severity_node)
    workflow.add_node("failure_mode_classification", failure_mode_classification_node)
    workflow.add_node("forecast_router", forecast_router_node)
    workflow.add_node("forecast", forecast_node)
    workflow.add_node("severity_update", severity_update_node)
    workflow.add_node("root_cause_diagnosis", root_cause_diagnosis_node)
    workflow.add_node("reliability_analysis", reliability_analysis_node)
    workflow.add_node("remediation_recommendation", remediation_recommendation_node)
    workflow.add_node("decision_validation", decision_validation_node)
    workflow.add_node("human_approval", human_approval_node)
    workflow.add_node("notification", notification_node)
    workflow.add_node("incident_summary", incident_summary_node)
    workflow.add_node("feedback_collection", feedback_collection_node)
    workflow.add_node("retraining_knowledge", retraining_knowledge_node)

    workflow.set_entry_point("collect")
    workflow.add_edge("collect", "metrics_feature")
    workflow.add_edge("metrics_feature", "log_intelligence")
    workflow.add_edge("log_intelligence", "trace_intelligence")
    workflow.add_edge("trace_intelligence", "feature_fusion")
    workflow.add_edge("feature_fusion", "threshold_evaluation")
    workflow.add_edge("threshold_evaluation", "initial_severity")
    workflow.add_edge("initial_severity", "failure_mode_classification")
    workflow.add_edge("failure_mode_classification", "forecast_router")
    workflow.add_edge("forecast_router", "forecast")
    workflow.add_edge("forecast", "severity_update")
    workflow.add_edge("severity_update", "root_cause_diagnosis")
    workflow.add_edge("root_cause_diagnosis", "reliability_analysis")
    workflow.add_edge("reliability_analysis", "remediation_recommendation")
    workflow.add_edge("remediation_recommendation", "decision_validation")
    workflow.add_edge("decision_validation", "human_approval")
    workflow.add_edge("human_approval", "notification")
    workflow.add_edge("notification", "incident_summary")
    workflow.add_edge("incident_summary", "feedback_collection")
    workflow.add_edge("feedback_collection", "retraining_knowledge")
    workflow.add_edge("retraining_knowledge", END)

    app_graph = workflow.compile()
except Exception:
    app_graph = None
