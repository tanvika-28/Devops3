"""
Node 10: Forecast Node (Failure-Specific)
Predicts metric trajectory curve & calculates Time-To-Failure (TTF).
"""
from pipeline.state import AgentState

def forecast_node(state: AgentState) -> AgentState:
    heap_now = state.feature_vector.get("heap_mb", 3248.0)
    growth_rate = state.feature_vector.get("heap_growth_rate", 18.5)
    max_heap = 3800.0

    remaining = max(0.0, max_heap - heap_now)
    ttf_sec = round(remaining / growth_rate, 1) if growth_rate > 0 else 900.0

    # Build forecast curve points
    forecast_curve = []
    for step in range(10):
        t_sec = step * 60
        val = min(max_heap, heap_now + (growth_rate * t_sec))
        forecast_curve.append({"t_sec": t_sec, "predicted_val": round(val, 1)})

    return state.evolve(
        forecast_curve=forecast_curve,
        ttf_seconds=ttf_sec,
        ttf_source="linear_growth_formula",
        p_failure_60s=0.93 if ttf_sec < 600 else 0.45
    )
