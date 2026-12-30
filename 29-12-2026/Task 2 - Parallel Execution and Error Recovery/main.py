import asyncio
import random
import time

MAX_RETRIES = 2
TOOL_DELAY = 1

ORDERS = {
    1042: {
        "order_id": 1042,
        "customer_id": 5,
        "amount": 2500,
        "status": "delivered"
    }
}

CUSTOMERS = {
    5: {
        "customer_id": 5,
        "name": "Sathish",
        "email": "sathish@example.com"
    }
}

POLICIES = {
    1042: {
        "eligible": True,
        "reason": "Order qualifies for refund"
    }
}


async def get_order(order_id):
    await asyncio.sleep(TOOL_DELAY)
    return ORDERS.get(order_id, {"error": "Order not found"})


async def get_customer(customer_id):
    await asyncio.sleep(TOOL_DELAY)
    return CUSTOMERS.get(customer_id, {"error": "Customer not found"})


async def check_policy(order_id):
    await asyncio.sleep(TOOL_DELAY)
    return POLICIES.get(order_id, {"error": "Policy not found"})


async def run_sequential():
    print("\n--- SEQUENTIAL EXECUTION ---")
    start = time.perf_counter()

    order = await get_order(1042)
    customer = await get_customer(5)
    policy = await check_policy(1042)

    elapsed = time.perf_counter() - start

    print("Order:", order)
    print("Customer:", customer)
    print("Policy:", policy)
    print(f"Sequential time: {elapsed:.2f} seconds")

    return elapsed


async def run_parallel():
    print("\n--- PARALLEL EXECUTION ---")
    start = time.perf_counter()

    order, customer, policy = await asyncio.gather(
        get_order(1042),
        get_customer(5),
        check_policy(1042)
    )

    elapsed = time.perf_counter() - start

    print("Order:", order)
    print("Customer:", customer)
    print("Policy:", policy)
    print(f"Parallel time: {elapsed:.2f} seconds")

    return elapsed


async def execute_tool(tool_name, fail_tool, attempts):
    if tool_name == fail_tool and attempts[tool_name] == 0:
        attempts[tool_name] += 1
        raise TimeoutError("timeout")

    if tool_name == "get_order":
        return await get_order(1042)

    if tool_name == "get_customer":
        return await get_customer(5)

    if tool_name == "check_policy":
        return await check_policy(1042)

    raise ValueError("Unknown tool")


async def call_with_retry(tool_name, fail_tool, attempts):
    for retry in range(MAX_RETRIES + 1):
        try:
            result = await execute_tool(
                tool_name, fail_tool, attempts
            )

            if retry > 0:
                print(f"Retry {retry} succeeded: {tool_name}")

            return {
                "tool": tool_name,
                "observation": result,
                "status": "SUCCESS"
            }

        except Exception as error:
            observation = {"error": str(error)}
            print(f"Tool failed: {observation['error']}")

            if retry < MAX_RETRIES:
                print(f"Retry {retry + 1}")
            else:
                return {
                    "tool": tool_name,
                    "observation": observation,
                    "status": "FAILED"
                }


async def run_agent(run_number):
    print(f"\n--- AGENT RUN {run_number} ---")

    tools = ["get_order", "get_customer", "check_policy"]
    fail_tool = random.choice(tools)
    attempts = {tool: 0 for tool in tools}

    print(f"Random failure selected: {fail_tool}")

    results = await asyncio.gather(
        *[
            call_with_retry(tool, fail_tool, attempts)
            for tool in tools
        ],
        return_exceptions=True
    )

    for result in results:
        if isinstance(result, Exception):
            print("Unexpected error handled:", result)
        else:
            print(
                result["tool"],
                "observation:",
                result["observation"]
            )

    print(f"Agent run {run_number} completed safely.")


async def main():
    print("=" * 55)
    print("TASK 2: PARALLEL EXECUTION AND ERROR RECOVERY")
    print("=" * 55)

    sequential_time = await run_sequential()
    parallel_time = await run_parallel()

    print("\n--- PERFORMANCE COMPARISON ---")
    print(f"Sequential: {sequential_time:.2f} seconds")
    print(f"Parallel: {parallel_time:.2f} seconds")
    print(f"Time saved: {sequential_time - parallel_time:.2f} seconds")

    print("\n--- ERROR RECOVERY: 3 RUNS ---")

    for run_number in range(1, 4):
        await run_agent(run_number)

    print("\nAll 3 agent runs completed.")
    print("Agent did not crash.")


if __name__ == "__main__":
    asyncio.run(main())
