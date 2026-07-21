"""
Main E-Commerce Application Simulator orchestrator.
Generates realistic telemetry stream every 2 seconds.
"""
import time
from typing import Dict, Any
from app_simulator.config import SimulatorConfig
from app_simulator.failure_injectors.memory_leak_injector import MemoryLeakInjector
from app_simulator.failure_injectors.cpu_saturation_injector import CpuSaturationInjector
from app_simulator.failure_injectors.bad_deploy_injector import BadDeployInjector
from app_simulator.failure_injectors.cache_stampede_injector import CacheStampedeInjector
from app_simulator.failure_injectors.cascading_failure_injector import CascadingFailureInjector
from app_simulator.emitters.metric_emitter import MetricEmitter
from app_simulator.emitters.log_emitter import LogEmitter, TraceEmitter, AlertEmitter
from pipeline.nodes.n01_collect_node import push_telemetry_bundle

INJECTOR_MAP = {
    "MEMORY_LEAK": MemoryLeakInjector(),
    "CPU_SATURATION": CpuSaturationInjector(),
    "BAD_DEPLOY": BadDeployInjector(),
    "CACHE_STAMPEDE": CacheStampedeInjector(),
    "CASCADING_FAILURE": CascadingFailureInjector(),
}

class ECommerceSimulator:
    def __init__(self, config: SimulatorConfig = None):
        self.config = config or SimulatorConfig()
        self.step = 0

    def generate_tick(self) -> Dict[str, Any]:
        """Generates a single telemetry tick bundle."""
        service_state = {}
        injector = INJECTOR_MAP.get(self.config.active_injector, MemoryLeakInjector())
        service_state = injector.apply(self.step, service_state)

        metrics = MetricEmitter.emit(service_state)
        log = LogEmitter.emit(service_state)
        traces = TraceEmitter.emit(service_state)
        alerts = AlertEmitter.emit(metrics)

        bundle = {
            "episode_id": self.config.episode_id,
            "elapsed_s": self.step * self.config.tick_interval_seconds,
            "metrics": metrics,
            "log": log,
            "traces": traces,
            "alerts": alerts,
        }

        self.step += 1
        push_telemetry_bundle(bundle)
        return bundle
