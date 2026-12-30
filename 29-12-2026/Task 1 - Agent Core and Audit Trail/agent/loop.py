import json
from tools.registry import execute_tool
from audit.logger import AuditLogger


MAX_ITERATIONS = 8


def run_agent(task):

    logger = AuditLogger()

    print("\nCUSTOMER REFUND AGENT")
    print("=" * 60)
    print("Task:", task)

    order_id = 1042
    customer_id = 5

    steps = [
        {
            "thought": "Retrieve order details",
            "action": "get_order",
            "input": {"order_id": order_id}
        },
        {
            "thought": "Check refund eligibility",
            "action": "check_policy",
            "input": {"order_id": order_id}
        },
        {
            "thought": "Issue refund after eligibility check",
            "action": "issue_refund",
            "input": {"order_id": order_id, "amount": 2500}
        }
    ]

    for index, step in enumerate(steps, start=1):

        if index > MAX_ITERATIONS:
            break

        observation = execute_tool(
            step["action"],
            step["input"]
        )

        logger.log_step(
            step=index,
            thought=step["thought"],
            action=step["action"],
            action_input=step["input"],
            observation=observation,
            tokens=50
        )

        print(f"\nStep {index}: {step['action']}")
        print("Observation:", observation)

        if step["action"] == "issue_refund":
            if observation["status"] == "PENDING APPROVAL":
                print("\nAgent stopped: Human approval required.")
                break

        if step["action"] == "check_policy":
            if not observation.get("eligible", False):
                print("\nAgent stopped: Refund not eligible.")
                break

    print("\nFULL AUDIT TRAIL")
    print("=" * 60)

    with open("audit/audit.jsonl", "r", encoding="utf-8") as file:
        for line in file:
            print(json.dumps(json.loads(line), indent=4))