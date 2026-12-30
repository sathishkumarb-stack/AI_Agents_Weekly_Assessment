"""Demonstration of routing, specialist agents, and parallel aggregation."""

from orchestrator import handle_request
from parallel_tasks import run_parallel_tasks


def main():
    requests = [
        "I want a refund for my damaged item",
        "Can you track my shipment?",
        "What payment methods do you accept?",
    ]

    print("========== ROUTER DEMO ==========")
    for request in requests:
        result = handle_request(request)
        print(f"Request: {result['request']}")
        print(f"Routed to: {result['agent']}")
        print(f"Answer: {result['answer']}\n")

    print("========== PARALLEL SUB-AGENTS ==========")
    print(run_parallel_tasks())


if __name__ == "__main__":
    main()
