"""
REST Router for notifications and postmortem report generation.
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from db.db_client import get_all_incidents, get_incident_by_id

router = APIRouter(tags=["reports"])

@router.get("/notifications")
def get_notifications() -> List[Dict[str, Any]]:
    incidents = get_all_incidents()
    history = []
    for inc in incidents:
        if inc.get("notified_role"):
            history.append({
                "incident_id": inc.get("incident_id"),
                "failure_mode": inc.get("failure_mode"),
                "severity": inc.get("severity"),
                "notified_role": inc.get("notified_role"),
                "notified_name": inc.get("notified_name"),
                "created_at": inc.get("created_at")
            })
    return history

@router.get("/postmortem/{incident_id}")
def get_postmortem(incident_id: str) -> Dict[str, Any]:
    inc = get_incident_by_id(incident_id)
    if not inc:
        raise HTTPException(status_code=404, detail="Incident not found")

    return {
        "incident_id": incident_id,
        "title": f"Postmortem Report: {inc.get('failure_mode')} on {inc.get('root_cause_service')}",
        "severity": inc.get("severity"),
        "root_cause_narrative": inc.get("root_cause_narrative"),
        "remediation_action": inc.get("remediation_action"),
        "selected_runbook": inc.get("selected_runbook"),
        "resolution_status": inc.get("resolution_status"),
        "timeline": [
            {"time": "00:00:00", "event": "Telemetry anomaly detected by collect_node"},
            {"time": "00:00:02", "event": f"Classifier predicted {inc.get('failure_mode')}"},
            {"time": "00:00:04", "event": f"Dependency Graph located root cause: {inc.get('root_cause_service')}"},
            {"time": "00:00:06", "event": f"On-Call role {inc.get('notified_role')} paged"},
        ]
    }
