"""Run two independent sub-tasks concurrently and aggregate the results."""

from concurrent.futures import ThreadPoolExecutor


def check_return_policy() -> str:
    return "Return policy: eligible items can be returned within 30 days."


def check_support_hours() -> str:
    return "Support hours: Monday to Saturday, 9:00 AM to 6:00 PM."


def run_parallel_tasks() -> str:
    """Execute independent tasks in parallel and combine their outputs."""
    with ThreadPoolExecutor(max_workers=2) as executor:
        policy_future = executor.submit(check_return_policy)
        hours_future = executor.submit(check_support_hours)

        policy_result = policy_future.result()
        hours_result = hours_future.result()

    return (
        "Aggregated answer:\n"
        f"1. {policy_result}\n"
        f"2. {hours_result}"
    )
