"""Orchestrator: route a request to the correct specialist agent."""

from agents.refund_agent import handle_refund
from agents.order_status_agent import handle_order_status
from agents.general_info_agent import handle_general_info
from router import route_request


def handle_request(request: str) -> dict:
    agent = route_request(request)

    handlers = {
        "refund": handle_refund,
        "order-status": handle_order_status,
        "general-info": handle_general_info,
    }

    answer = handlers[agent](request)
    return {"request": request, "agent": agent, "answer": answer}
