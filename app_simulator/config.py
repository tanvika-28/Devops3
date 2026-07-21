"""
Configuration for the Python E-Commerce Application Simulator.
"""
from pydantic import BaseModel

class SimulatorConfig(BaseModel):
    episode_id: str = "ep-demo-001"
    tick_interval_seconds: float = 2.0
    speed: float = 1.0
    active_injector: str = "MEMORY_LEAK"  # MEMORY_LEAK, CPU_SATURATION, BAD_DEPLOY, etc.
    noise_level: float = 0.05
    redis_url: str = "redis://localhost:6379/0"
