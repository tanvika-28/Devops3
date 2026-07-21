"""
Abstract Base Class for all Expert Agents in AgentOps.
Enforces evaluate() and build_evidence() contracts.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any
from pipeline.state import AgentState


class BaseExpert(ABC):
    mode_name: str = "BASE"

    @abstractmethod
    def evaluate(self, state: AgentState) -> float:
        """Returns confidence score between 0.0 and 1.0 that this failure mode is active."""
        pass

    @abstractmethod
    def build_evidence(self, state: AgentState) -> Dict[str, Any]:
        """Returns evidence dictionary explaining diagnostic signals."""
        pass
