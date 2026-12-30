import pytest

from main import (
    get_order,
    get_customer,
    check_policy,
    call_with_retry
)


@pytest.mark.asyncio
async def test_get_order():
    result = await get_order(1042)
    assert result["order_id"] == 1042


@pytest.mark.asyncio
async def test_get_customer():
    result = await get_customer(5)
    assert result["customer_id"] == 5


@pytest.mark.asyncio
async def test_check_policy():
    result = await check_policy(1042)
    assert result["eligible"] is True


@pytest.mark.asyncio
async def test_retry_after_timeout():
    attempts = {
        "get_order": 0,
        "get_customer": 0,
        "check_policy": 0
    }

    result = await call_with_retry(
        "get_order",
        "get_order",
        attempts
    )

    assert result["status"] == "SUCCESS"
    assert result["observation"]["order_id"] == 1042
    assert attempts["get_order"] == 1
