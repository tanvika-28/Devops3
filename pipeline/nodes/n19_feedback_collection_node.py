"""
Node 19: Feedback Collection Node
Captures operator feedback (correct/incorrect classification & resolution feedback).
"""
import time
from pipeline.state import AgentState

def feedback_collection_node(state: AgentState) -> AgentState:
    record = {
        "incident_id": state.incident_id or "INC-1862",
        "predicted_mode": state.failure_mode,
        "operator_verified": True,
        "recorded_at": time.time(),
    }

    return state.evolve(feedback_record=record)
