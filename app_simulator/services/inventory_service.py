"""
Simulates Inventory Service & Cache Service microservice states.
"""
from pydantic import BaseModel

class InventoryServiceState(BaseModel):
    service_name: str = "inventory-svc"
    db_connection_wait_ms: float = 15.0
    active_connections: int = 10
    max_connections: int = 100
    status: str = "HEALTHY"

class CacheServiceState(BaseModel):
    service_name: str = "redis-cache"
    hit_rate: float = 0.98
    evicted_keys: int = 0
    connected_clients: int = 150
    status: str = "HEALTHY"
