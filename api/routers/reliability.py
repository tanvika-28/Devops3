"""
REST Router for Weibull reliability & MTBF/MTTR analytics.
"""
from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(tags=["reliability"])

@router.get("/reliability")
def get_reliability() -> Dict[str, Any]:
    return {
        "availability_pct": 99.94,
        "overall_mtbf_hours": 148.5,
        "overall_mttr_hours": 0.35,
        "weibull_by_mode": {
            "MEMORY_LEAK": {"shape_k": 1.85, "scale_lambda": 120.0, "mtbf_hours": 106.5, "mttr_hours": 0.45},
            "CPU_SATURATION": {"shape_k": 2.10, "scale_lambda": 180.0, "mtbf_hours": 159.2, "mttr_hours": 0.25},
            "DB_SLOWDOWN_CACHE_STAMPEDE": {"shape_k": 1.45, "scale_lambda": 95.0, "mtbf_hours": 86.1, "mttr_hours": 0.50},
        }
    }
