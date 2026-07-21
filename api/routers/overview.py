"""
REST Router for overview Golden Signals & severity counters.
"""
from fastapi import APIRouter
from typing import Dict, Any
from db.db_client import get_all_incidents

router = APIRouter(tags=["overview"])

@router.get("/overview")
def get_overview() -> Dict[str, Any]:
    incidents = get_all_incidents()
    counts = {"P1": 0, "P2": 0, "P3": 0, "P4": 0}
    for inc in incidents:
        sev = inc.get("severity", "P4")
        if sev in counts:
            counts[sev] += 1

    return {
        "severity_counts": counts,
        "total_incidents": len(incidents),
        "system_status": "DEGRADED" if counts["P1"] > 0 else "HEALTHY",
        "golden_signals": {
            "avg_latency_ms": 68.5,
            "error_rate_pct": 0.02,
            "cpu_util_pct": 42.0,
            "memory_util_pct": 58.0
        }
    }
