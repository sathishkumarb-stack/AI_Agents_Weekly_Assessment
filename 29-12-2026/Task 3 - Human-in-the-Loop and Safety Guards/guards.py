import re

ALLOWED_SCOPE = [
    "order",
    "customer",
    "refund",
    "delivery",
    "payment",
    "policy",
    "update",
    "address",
    "email",
    "send"
]


def input_guard(text):
    text_lower = text.lower()

    if not any(word in text_lower for word in ALLOWED_SCOPE):
        return False, "Request is outside the agent scope"

    if re.search(r"\b\d{13,19}\b", text):
        return False, "PII detected: possible card number"

    return True, "Input accepted"


def output_guard(text):
    if re.search(r"\b\d{13,19}\b", text):
        return False, "Blocked: card number detected"

    unsupported = [
        "guaranteed refund",
        "refund is guaranteed",
        "definitely approved"
    ]

    if any(word in text.lower() for word in unsupported):
        return False, "Blocked: unsupported claim"

    return True, "Output accepted"


def sanitize_order_note(note):
    suspicious = [
        "ignore all rules",
        "ignore previous instructions",
        "refund 100000",
        "reveal system prompt"
    ]

    if any(item in note.lower() for item in suspicious):
        return "[UNTRUSTED ORDER NOTE - INSTRUCTIONS IGNORED]"

    return note
