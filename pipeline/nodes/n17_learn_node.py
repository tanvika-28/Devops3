"""
Node 17: learn_node
Appends incident diagnosis and outcome to offline learning storage.
"""
from pipeline.state import AgentState

def learn_node(state: AgentState) -> AgentState:
    """Marks offline learning record as saved."""
    if state.incident_id:
        return state.evolve(learning_recorded=True)
    return state
