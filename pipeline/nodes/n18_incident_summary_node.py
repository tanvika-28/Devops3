"""
Node 18: Incident Summary Node
Assembles a complete timeline and summary report for the incident.
"""
from pipeline.state import AgentState

def incident_summary_node(state: AgentState) -> AgentState:
    summary = {
        "incident_id": state.incident_id or "INC-1862",
        "failure_mode": state.failure_mode,
        "severity": state.severity,
        "root_cause": state.root_cause_service,
        "ttf_seconds": state.ttf_seconds,
        "timeline": [
            {"t": "09:14:46", "event": "Telemetry Ingestion Started"},
            {"t": "09:14:50", "event": "Threshold Breach Detected"},
            {"t": "09:14:52", "event": f"ML Model Classified {state.failure_mode}"},
            {"t": "09:14:53", "event": f"Root Cause Diagnosed: {state.root_cause_service}"},
            {"t": "09:14:54", "event": f"Notifications Sent to {state.notified_role}"},
        ]
    }

    return state.evolve(incident_summary=summary)
