"""
Node 04: tumbling_window_node
Applies a 10-cycle tumbling majority vote window to stabilize noisy classifier predictions.
"""
from collections import Counter, deque
from pipeline.state import AgentState

# 10-cycle rolling window of raw classifier predictions
WINDOW_BUFFER = deque(maxlen=10)

def tumbling_window_node(state: AgentState) -> AgentState:
    """Computes majority vote and stability score over last 10 cycles."""
    current_pred = "NONE"
    if state.classifier_output:
        current_pred = state.classifier_output.predicted_class

    WINDOW_BUFFER.append(current_pred)

    counts = Counter(WINDOW_BUFFER)
    dominant_state, top_count = counts.most_common(1)[0]
    stability_score = round(top_count / len(WINDOW_BUFFER), 4)

    return state.evolve(
        dominant_state=dominant_state,
        stability_score=stability_score
    )
