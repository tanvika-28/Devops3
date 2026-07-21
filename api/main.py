"""
FastAPI Backend Main Server Entry Point.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import telemetry, incidents, overview, reliability, notifications

app = FastAPI(
    title="AgentOps API Server",
    description="AI Multi-Agent Incident Intelligence Platform REST & WebSocket Server",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(telemetry.router)
app.include_router(incidents.router, prefix="/api")
app.include_router(overview.router, prefix="/api")
app.include_router(reliability.router, prefix="/api")
app.include_router(notifications.router, prefix="/api")

@app.get("/")
def root_check():
    return {"status": "ok", "app": "AgentOps Platform API", "version": "1.0.0"}
