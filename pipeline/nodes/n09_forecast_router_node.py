"""
Node 9: Forecast Router Node
Routes to failure-specific forecasting model based on classified failure_mode.
"""
from pipeline.state import AgentState

def forecast_router_node(state: AgentState) -> AgentState:
    mode = state.failure_mode
    route_map = {
        "MEMORY_LEAK": "linear_heap_extrapolation",
        "CPU_SATURATION": "logistic_trend_curve",
        "LATENCY_SPIKE": "exponential_quantile_forecast",
    }
    model_route = route_map.get(mode, "default_time_series_forecast")

    return state.evolve(model_route=model_route)
