TOOLS = {
    "get_order": "READ",
    "get_customer": "READ",
    "check_policy": "READ",
    "update_address": "WRITE",
    "issue_refund": "DELETE_SEND",
    "send_email": "DELETE_SEND"
}


def get_risk_level(tool_name):
    return TOOLS.get(tool_name, "BLOCKED")


def can_execute_automatically(tool_name):
    return get_risk_level(tool_name) == "READ"


def requires_notification(tool_name):
    return get_risk_level(tool_name) == "WRITE"


def requires_approval(tool_name):
    return get_risk_level(tool_name) == "DELETE_SEND"
