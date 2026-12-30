from tools.registry import (
    TOOL_REGISTRY,
    execute_tool,
    get_order,
    check_policy,
    issue_refund
)

from agent.loop import MAX_ITERATIONS


def test_tool_registry():
    assert len(TOOL_REGISTRY) == 5


def test_tool_schema():
    for tool in TOOL_REGISTRY.values():
        assert "schema" in tool
        assert "risk_level" in tool
        assert "fn" in tool


def test_get_order():
    result = get_order(1042)

    assert result["customer_id"] == 5


def test_check_policy():
    result = check_policy(1042)

    assert result["eligible"] is True


def test_issue_refund():
    result = issue_refund(1042, 2500)

    assert result["status"] == "PENDING APPROVAL"


def test_max_iterations():
    assert MAX_ITERATIONS == 8


def test_unknown_tool():
    try:
        execute_tool("unknown_tool", {})
        assert False
    except ValueError:
        assert True