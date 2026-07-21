"""
MemoryExpert Agent: Evaluates MEMORY_LEAK signals (Heap growth rate, GC pauses, OOM log patterns).
"""
from typing import Dict, Any
from pipeline.state import AgentState
from pipeline.nodes.experts.base_expert import BaseExpert


class MemoryExpert(BaseExpert):
    mode_name = "MEMORY_LEAK"

    def evaluate(self, state: AgentState) -> float:
        feats = state.classifier_input or {}
        mem = feats.get("memory_utilization", 0)
        heap = feats.get("heap_mb", 0)
        heap_growth = feats.get("heap_growth_rate", 0)
        gc_pause = feats.get("gc_pause_p99", 0)
        log = state.raw_log or {}

        score = 0.0
        if mem > 0.70:
            score += 0.30
        if mem > 0.85:
            score += 0.30
        if heap_growth > 10.0:
            score += 0.20
        if gc_pause > 150:
            score += 0.15
        if "OutOfMemory" in str(log.get("message", "")) or "heap" in str(log.get("message", "")):
            score += 0.25

        return min(round(score, 4), 1.0)

    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        feats = state.classifier_input or {}
        return {
            "mode": self.mode_name,
            "memory_utilization": feats.get("memory_utilization"),
            "heap_mb": feats.get("heap_mb"),
            "heap_growth_rate": feats.get("heap_growth_rate"),
            "gc_pause_p99": feats.get("gc_pause_p99"),
            "indicator": "Monotonic heap growth and elevated GC pauses detected",
        }
