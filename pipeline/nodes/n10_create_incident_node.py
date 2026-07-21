"""
Node 10: create_incident_node
Generates unique incident_id or deduplicates existing active incident.
"""
import uuid
import time
from pipeline.state import AgentState

ACTIVE_INCIDENTS = {}

def create_incident_node(state: AgentState) -> AgentState:
    """Creates new incident record or assigns existing active incident ID."""
    if state.predicted_failure_mode == "NONE":
        return state.evolve(incident_id=None, incident_status="CLOSED")

    key = f"{state.episode_id}_{state.predicted_failure_mode}_{state.root_cause_service}"

    if key in ACTIVE_INCIDENTS:
        incident_id = ACTIVE_INCIDENTS[key]
        status = "ACTIVE"
    else:
        incident_id = f"INC-{uuid.uuid4().hex[:8].upper()}"
        ACTIVE_INCIDENTS[key] = incident_id
        status = "NEW"

    state_updated = state.evolve(
        incident_id=incident_id,
        incident_status=status
    )
    try:
        from db.db_client import save_incident
        save_incident(state_updated.model_dump())
    except Exception:
        pass

    return state_updated
