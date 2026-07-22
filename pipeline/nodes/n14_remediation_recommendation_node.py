"""
Node 14: Remediation Recommendation Node
Selects corrective runbooks & recommended actions based on root cause & failure mode.
"""
from pipeline.state import AgentState

def remediation_recommendation_node(state: AgentState) -> AgentState:
    mode = state.failure_mode

    mode_actions = {
        "MEMORY_LEAK": [
            "Restart Service",
            "Capture Heap Dump",
            "Review Recent Deploys",
            "Check for Retained Objects",
            "Increase JVM Heap",
            "Monitor GC Pauses"
        ],
        "CPU_SATURATION": [
            "Auto-Scale Pods",
            "Kill High-CPU Worker",
            "Throttle Batch Jobs",
            "Inspect Thread Dumps",
            "Profile Hot Methods",
            "Adjust CPU Limits"
        ]
    }

    runbook_map = {
        "MEMORY_LEAK": "knowledge_base/runbooks/memory_leak.sh",
        "CPU_SATURATION": "knowledge_base/runbooks/cpu_scale_out.sh",
        "DB_SLOWDOWN_CACHE_STAMPEDE": "knowledge_base/runbooks/cache_warm.sh",
        "BAD_DEPLOY": "knowledge_base/runbooks/rollback.sh",
        "CASCADING_FAILURE": "knowledge_base/runbooks/circuit_break.sh",
    }

    actions = mode_actions.get(mode, mode_actions["MEMORY_LEAK"])
    runbook = runbook_map.get(mode, f"knowledge_base/runbooks/{mode.lower()}.sh" if mode else "knowledge_base/runbooks/circuit_break.sh")

    return state.evolve(
        recommended_actions=actions,
        selected_runbook=runbook,
        remediation_action=actions[0]
    )
