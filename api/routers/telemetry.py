"""
WebSocket Router for live telemetry streaming every 2s.
"""
import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app_simulator.simulator import ECommerceSimulator
from pipeline.state import AgentState
from pipeline.graph import run_pipeline

router = APIRouter(tags=["telemetry"])

ACTIVE_SIMULATOR = ECommerceSimulator()
PIPELINE_STATE = AgentState()

@router.websocket("/ws/telemetry/{episode_id}")
async def telemetry_websocket(websocket: WebSocket, episode_id: str):
    await websocket.accept()
    global PIPELINE_STATE
    try:
        while True:
            # 1. Generate simulator tick
            bundle = ACTIVE_SIMULATOR.generate_tick()

            # 2. Run LangGraph Pipeline
            PIPELINE_STATE = run_pipeline(PIPELINE_STATE)

            # 3. Stream state to WebSocket client
            payload = {
                "telemetry": bundle,
                "pipeline_state": PIPELINE_STATE.model_dump(),
            }
            await websocket.send_json(payload)
            await asyncio.sleep(2.0)
    except WebSocketDisconnect:
        pass
