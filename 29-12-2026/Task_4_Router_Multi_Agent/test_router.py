"""Nine routing tests: three requests for each specialist agent."""

import pytest
from router import route_request


TEST_CASES = [
    ("I want a refund for my damaged item", "refund"),
    ("Please return my purchase and give my money back", "refund"),
    ("How do I get reimbursed for this order?", "refund"),

    ("Where is my order? I need the order status", "order-status"),
    ("Can you track my shipment?", "order-status"),
    ("Has my package been dispatched for delivery?", "order-status"),

    ("What are your business hours?", "general-info"),
    ("Tell me about the products you sell", "general-info"),
    ("What payment methods do you accept?", "general-info"),
]


@pytest.mark.parametrize("request, expected_agent", TEST_CASES)
def test_request_routing(request, expected_agent):
    assert route_request(request) == expected_agent


def test_routing_accuracy_is_100_percent():
    correct = sum(
        route_request(request) == expected
        for request, expected in TEST_CASES
    )
    accuracy = correct / len(TEST_CASES)
    assert correct == 9
    assert accuracy == 1.0
