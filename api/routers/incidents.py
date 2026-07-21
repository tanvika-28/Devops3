"""
REST Router for incident management & human approval gate.
"""
from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from db.db_client import get_all_incidents, get_incident_by_id, update_incident_status

router = APIRouter(tags=["incidents"])

class ActionRequest(BaseModel):
    corrected_mode: Optional[str] = None

@router.get("/incidents")
def list_incidents() -> List[Dict[str, Any]]:
    return get_all_incidents()

@router.get("/incidents/{incident_id}")
def get_incident(incident_id: str) -> Dict[str, Any]:
    inc = get_incident_by_id(incident_id)
    if not inc:
        raise HTTPException(status_code=404, detail="Incident not found")
    return inc

@router.post("/incidents/{incident_id}/approve")
def approve_incident(incident_id: str) -> Dict[str, str]:
    success = update_incident_status(incident_id, "APPROVED_RESOLVED")
    if not success:
        raise HTTPException(status_code=400, detail="Failed to update incident")
    return {"status": "success", "message": f"Incident {incident_id} approved and resolved"}

@router.post("/incidents/{incident_id}/reject")
def reject_incident(incident_id: str, req: ActionRequest) -> Dict[str, str]:
    success = update_incident_status(incident_id, "REJECTED_CORRECTED", req.corrected_mode)
    if not success:
        raise HTTPException(status_code=400, detail="Failed to update incident")
    return {"status": "success", "message": f"Incident {incident_id} rejected with correction recorded"}
