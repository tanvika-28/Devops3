"""
Simulates Payment Service microservice state (primary site of memory leak / GC pauses).
"""
from pydantic import BaseModel

class PaymentServiceState(BaseModel):
    service_name: str = "payment-svc"
    heap_mb: float = 180.0
    max_heap_mb: float = 3800.0
    memory_utilization: float = 0.20
    gc_pause_p99_ms: float = 12.0
    p99_latency_ms: float = 65.0
    error_rate: float = 0.01
    status: str = "HEALTHY"
