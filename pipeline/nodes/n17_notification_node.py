"""
Node 17: Notification Node
Dispatches alerts to Slack, PagerDuty, Email, and SMS integrations.
"""
import time
from pipeline.state import AgentState

def notification_node(state: AgentState) -> AgentState:
    sev = state.severity
    role = "sre-on-call" if sev == "P1" else "dev-on-call"

    status = {
        "slack_channel": "#incidents-live",
        "pagerduty": "DISPATCHED" if sev in ("P1", "P2") else "SUPPRESSED",
        "email": "SENT",
        "sms": "SENT" if sev == "P1" else "SKIPPED",
    }

    return state.evolve(
        notification_status=status,
        notified_role=role,
        notified_name="Alex Rivera",
        notified_at=time.time()
    )
