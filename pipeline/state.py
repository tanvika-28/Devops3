"""
AgentState specification for AgentOps LangGraph Pipeline (20-Node Architecture).
Every node reads from and writes to an instance of AgentState.
"""
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field


class ClassifierOutput(BaseModel):
    softmax: Dict[str, float] = Field(default_factory=dict)
    predicted_class: str = "NONE"
    entropy: float = 0.0
    top_confidence: float = 0.0


class AgentState(BaseModel):
    # Telemetry Data (Node 1: Collect Node)
    episode_id: str = "ep-demo-001"
    elapsed_s: float = 0.0
    collected_at: float = 0.0
    raw_metrics: Dict[str, Any] = Field(default_factory=dict)
    raw_log: Dict[str, Any] = Field(default_factory=dict)
    raw_spans: List[Dict[str, Any]] = Field(default_factory=list)
    raw_alerts: List[Dict[str, Any]] = Field(default_factory=list)

    # Feature Intelligence (Nodes 2, 3, 4, 5)
    metric_features: Dict[str, float] = Field(default_factory=dict)
    log_features: Dict[str, Any] = Field(default_factory=dict)
    trace_features: Dict[str, Any] = Field(default_factory=dict)
    feature_vector: Dict[str, float] = Field(default_factory=dict)

    # Threshold & Initial Severity (Nodes 6, 7)
    threshold_status: Dict[str, str] = Field(default_factory=dict)
    initial_severity: str = "P4"

    # Failure Mode Classification & Forecasting (Nodes 8, 9, 10)
    failure_mode: str = "MEMORY_LEAK"
    predicted_failure_mode: str = "MEMORY_LEAK"
    prediction_confidence: float = 0.95
    model_route: str = "memory_leak_forecast"
    forecast_curve: List[Dict[str, Any]] = Field(default_factory=list)
    ttf_seconds: Optional[float] = 612.0
    ttf_source: Optional[str] = "growth_rate_formula"

    # Severity Update & Root Cause (Nodes 11, 12)
    updated_severity: str = "P3"
    severity: str = "P3"
    severity_reason: str = "TTF < 15m linear heap escalation"
    root_cause: Dict[str, Any] = Field(default_factory=dict)
    root_cause_service: Optional[str] = "payment-svc"
    blast_radius_services: List[str] = Field(default_factory=list)
    blast_size: int = 1

    # Reliability Analysis (Node 13)
    reliability_metrics: Dict[str, Any] = Field(default_factory=dict)

    # Remediation & Governance (Nodes 14, 15, 16)
    recommended_actions: List[str] = Field(default_factory=list)
    selected_runbook: Optional[str] = "runbooks/restart_service.sh"
    remediation_action: Optional[str] = "Restart Service"
    decision_status: str = "VALIDATED"
    approval_status: str = "APPROVED"
    auto_remediated: bool = False
    resolution_status: str = "IN_PROGRESS"

    # Notification & Incident Summary (Nodes 17, 18)
    notification_status: Dict[str, Any] = Field(default_factory=dict)
    notified_role: Optional[str] = "sre-on-call"
    notified_name: Optional[str] = "Alex Rivera"
    notified_at: Optional[float] = None
    incident_id: Optional[str] = "INC-1862"
    incident_summary: Dict[str, Any] = Field(default_factory=dict)

    # Feedback & Knowledge Update (Nodes 19, 20)
    feedback_record: Dict[str, Any] = Field(default_factory=dict)
    updated_models: Dict[str, Any] = Field(default_factory=dict)
    learning_recorded: bool = True

    # Auxiliary Fields for Compatibility
    classifier_input: Dict[str, float] = Field(default_factory=dict)
    classifier_output: Optional[ClassifierOutput] = None
    dominant_state: str = "MEMORY_LEAK"
    expert_votes: Dict[str, float] = Field(default_factory=dict)
    evidence: Dict[str, Any] = Field(default_factory=dict)
    dependency_graph: Dict[str, List[str]] = Field(default_factory=dict)

    def evolve(self, **kwargs) -> "AgentState":
        """Returns a copy of AgentState with updated fields."""
        data = self.model_dump()
        data.update(kwargs)
        return AgentState(**data)
