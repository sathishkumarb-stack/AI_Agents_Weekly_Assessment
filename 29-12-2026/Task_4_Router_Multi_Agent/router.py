"""Rule-based router for the three specialist agents."""

from typing import Literal

AgentType = Literal["refund", "order-status", "general-info"]

REFUND_KEYWORDS = {
    "refund", "money back", "return", "reimburse", "cancel and refund"
}
ORDER_KEYWORDS = {
    "order status", "track", "tracking", "delivery", "shipped",
    "where is my order", "dispatch", "arrived"
}


def route_request(request: str) -> AgentType:
    """Classify a customer request and return the specialist agent name."""
    text = request.lower().strip()

    if any(keyword in text for keyword in REFUND_KEYWORDS):
        return "refund"
    if any(keyword in text for keyword in ORDER_KEYWORDS):
        return "order-status"
    return "general-info"
