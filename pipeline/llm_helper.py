"""
LLM Helper utility with template fallback generator.
Produces human-readable diagnostic narratives and incident reports.
"""
import os
from typing import Dict, Any


def generate_root_cause_narrative(
    failure_mode: str,
    root_cause_service: str,
    blast_radius: list,
    evidence: Dict[str, Any]
) -> str:
    """Generates structured human-readable narrative explaining incident root cause."""
    indicator = evidence.get("indicator", "Elevated system degradation metrics observed.")
    blast_str = ", ".join(blast_radius) if blast_radius else "No downstream cascade detected"

    narrative = (
        f"**Root Cause Diagnosis**: An anomaly of type **{failure_mode}** originated in the **{root_cause_service}** microservice.\n\n"
        f"**Diagnostic Evidence**: {indicator}\n\n"
        f"**Impact Radius**: Downstream impact observed across services: [{blast_str}]. "
        f"Immediate intervention is recommended to prevent cascade escalation."
    )

    return narrative
