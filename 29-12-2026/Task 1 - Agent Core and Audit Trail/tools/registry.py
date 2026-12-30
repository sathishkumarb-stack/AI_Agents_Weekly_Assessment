from data.mock_data import ORDERS, CUSTOMERS, POLICIES


def get_order(order_id: int):
    return ORDERS.get(order_id, {"error": "Order not found"})


def get_customer(customer_id: int):
    customer = CUSTOMERS.get(customer_id)

    if not customer:
        return {"error": "Customer not found"}

    return customer


def check_policy(order_id: int):
    return POLICIES.get(
        order_id,
        {"eligible": False, "reason": "Policy not found"}
    )


def draft_email(customer_id: int, text: str):
    customer = CUSTOMERS.get(customer_id)

    if not customer:
        return {"error": "Customer not found"}

    return {
        "status": "DRAFTED",
        "to": customer["email"],
        "text": text
    }


def issue_refund(order_id: int, amount: float):
    return {
        "status": "PENDING APPROVAL",
        "order_id": order_id,
        "amount": amount,
        "message": "Human approval required"
    }


TOOL_REGISTRY = {
    "get_order": {
        "fn": get_order,
        "schema": {"order_id": "integer"},
        "risk_level": "READ"
    },
    "get_customer": {
        "fn": get_customer,
        "schema": {"customer_id": "integer"},
        "risk_level": "READ"
    },
    "check_policy": {
        "fn": check_policy,
        "schema": {"order_id": "integer"},
        "risk_level": "READ"
    },
    "draft_email": {
        "fn": draft_email,
        "schema": {
            "customer_id": "integer",
            "text": "string"
        },
        "risk_level": "WRITE"
    },
    "issue_refund": {
        "fn": issue_refund,
        "schema": {
            "order_id": "integer",
            "amount": "number"
        },
        "risk_level": "DELETE_SEND"
    }
}


def execute_tool(tool_name, arguments):
    if tool_name not in TOOL_REGISTRY:
        raise ValueError(f"Unknown tool: {tool_name}")

    tool = TOOL_REGISTRY[tool_name]

    if tool["risk_level"] == "DELETE_SEND":
        result = tool["fn"](**arguments)

        # Refund is never automatically completed.
        return result

    return tool["fn"](**arguments)