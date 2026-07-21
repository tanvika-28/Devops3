"""
Simulates Order Service microservice state and throughput.
"""
from pydantic import BaseModel

class OrderServiceState(BaseModel):
    service_name: str = "order-svc"
    cpu_utilization: float = 35.0
    memory_utilization: float = 40.0
    active_threads: int = 25
    thread_queue: int = 0
    p99_latency_ms: float = 45.0
    status: str = "HEALTHY"
