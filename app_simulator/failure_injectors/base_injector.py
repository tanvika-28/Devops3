"""
Abstract Base Class for Application Simulator Failure Injectors.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseInjector(ABC):
    mode_name: str = "BASE"

    @abstractmethod
    def apply(self, step: int, service_state: Dict[str, Any]) -> Dict[str, Any]:
        """Modifies service_state dictionary to inject progressive failure pattern over tick steps."""
        pass
