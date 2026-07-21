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

    actions = mode_actions.get(mode, mode_actions["MEMORY_LEAK"])

    return state.evolve(
        recommended_actions=actions,
        selected_runbook=f"runbooks/{actions[0].lower().replace(' ', '_')}.sh",
        remediation_action=actions[0]
    )
