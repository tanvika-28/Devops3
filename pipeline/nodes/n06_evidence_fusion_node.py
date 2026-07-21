"""
Node 06: evidence_fusion_node
Runs active Expert Agents in parallel, compares confidence scores, and declares winning diagnosis.
"""
from typing import Dict
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert
from pipeline.nodes.experts.cpu_expert import CpuExpert
from pipeline.nodes.experts.memory_expert import MemoryExpert
from pipeline.nodes.experts.db_cache_expert import DbCacheExpert
from pipeline.nodes.experts.cascade_expert import CascadeExpert
from pipeline.nodes.experts.bad_deploy_expert import BadDeployExpert
from pipeline.nodes.experts.queue_expert import QueueExpert
from pipeline.nodes.experts.retry_expert import RetryExpert
from pipeline.nodes.experts.disk_expert import DiskExpert
from pipeline.nodes.experts.latency_expert import LatencyExpert
from pipeline.nodes.experts.error_storm_expert import ErrorStormExpert
from pipeline.nodes.experts.dependency_timeout_expert import DependencyTimeoutExpert
from pipeline.nodes.experts.unknown_expert import UnknownExpert

EXPERT_REGISTRY: Dict[str, BaseExpert] = {
    "CPU_SATURATION": CpuExpert(),
    "MEMORY_LEAK": MemoryExpert(),
    "DB_SLOWDOWN_CACHE_STAMPEDE": DbCacheExpert(),
    "CASCADING_FAILURE": CascadeExpert(),
    "BAD_DEPLOY": BadDeployExpert(),
    "QUEUE_BACKUP": QueueExpert(),
    "RETRY_STORM": RetryExpert(),
    "DISK_IO_SATURATION": DiskExpert(),
    "LATENCY_SPIKE": LatencyExpert(),
    "ERROR_STORM": ErrorStormExpert(),
    "DEPENDENCY_TIMEOUT": DependencyTimeoutExpert(),
    "UNKNOWN": UnknownExpert(),
}

def evidence_fusion_node(state: AgentState) -> AgentState:
    """Executes active experts, collects votes, and picks highest confidence diagnosis."""
    expert_votes = {}
    evidence_bundle = {}

    for mode in state.active_experts:
        expert = EXPERT_REGISTRY.get(mode)
        if expert:
            score = expert.evaluate(state)
            evid = expert.build_evidence(state)
            expert_votes[mode] = score
            evidence_bundle[mode] = evid
        else:
            expert_votes[mode] = 0.10

    if not expert_votes:
        expert_votes["UNKNOWN"] = 0.50

    winning_mode = max(expert_votes, key=expert_votes.get)
    winning_confidence = expert_votes[winning_mode]

    return state.evolve(
        expert_votes=expert_votes,
        predicted_failure_mode=winning_mode,
        prediction_confidence=winning_confidence,
        evidence=evidence_bundle.get(winning_mode, {})
    )
