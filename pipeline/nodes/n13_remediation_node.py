"""
Node 13: remediation_node
Selects remediation runbook and evaluates auto-execution criteria.
"""
from pipeline.state import AgentState

REMEDIATION_MAP = {
    "MEMORY_LEAK": {
        "runbook": "knowledge_base/runbooks/memory_leak.sh",
        "action": "Restart deployment pod: kubectl rollout restart deploy/payment-svc",
        "auto_execute": False,
    },
    "CPU_SATURATION": {
        "runbook": "knowledge_base/runbooks/cpu_scale_out.sh",
        "action": "Scale deployment: kubectl scale deploy/order-svc --replicas=6",
        "auto_execute": True,
    },
    "DB_SLOWDOWN_CACHE_STAMPEDE": {
        "runbook": "knowledge_base/runbooks/cache_warm.sh",
        "action": "Pre-warm Redis cache with top 1000 key set",
        "auto_execute": True,
    },
    "BAD_DEPLOY": {
        "runbook": "knowledge_base/runbooks/rollback.sh",
        "action": "Rollback deployment: kubectl rollout undo deploy/payment-svc",
        "auto_execute": False,
    },
    "CASCADING_FAILURE": {
        "runbook": "knowledge_base/runbooks/circuit_break.sh",
        "action": "Trip circuit breaker on downstream HTTP payment-svc client",
        "auto_execute": False,
    },
}

def remediation_node(state: AgentState) -> AgentState:
    """Selects runbook script and auto-remediation flag."""
    mode = state.predicted_failure_mode
    rule = REMEDIATION_MAP.get(mode, {})

    runbook = rule.get("runbook", "knowledge_base/runbooks/circuit_break.sh")
    action = rule.get("action", f"Investigate anomaly on {state.root_cause_service}")
    can_auto = rule.get("auto_execute", False)

    auto_exec = (can_auto and state.prediction_confidence >= 0.95 and state.severity != "P1")

    return state.evolve(
        selected_runbook=runbook,
        remediation_action=action,
        auto_remediated=auto_exec
    )
