# Task 1 - Agent Core and Audit Trail

## Project Overview

This project implements a customer refund agent using a Python-based tool registry, agent execution loop, risk-level enforcement, and JSONL audit logging.

The agent processes the request:

**"Customer 5 asks for a refund for order 1042"**

It retrieves order details, checks refund eligibility, and requests human approval before issuing a refund.

## Project Structure

```text
Task 1 - Agent Core and Audit Trail/
│
├── main.py
├── requirements.txt
├── README.md
│
├── tools/
│   └── registry.py
│
├── agent/
│   └── loop.py
│
├── audit/
│   ├── logger.py
│   └── audit.jsonl
│
├── data/
│   └── mock_data.py
│
└── tests/
    └── test_agent.py
```

## Tools Registry

The project contains five registered tools:

| Tool | Risk Level | Purpose |
|---|---|---|
| get_order | READ | Retrieve order details |
| get_customer | READ | Retrieve customer details |
| check_policy | READ | Verify refund eligibility |
| draft_email | WRITE | Draft customer email |
| issue_refund | DELETE_SEND | Request refund approval |

Each tool contains a function, input schema, and risk level.

## Agent Loop

The agent loop supports a maximum of 8 iterations.

Stopping conditions:

1. Final answer received.
2. Terminal tool signal received.
3. Maximum iteration limit reached.
4. Refund is not eligible.
5. Human approval is required.

## Audit Logging

Every executed step is recorded in `audit/audit.jsonl`.

The audit record contains:

- run_id
- timestamp
- step
- thought
- action
- action_input
- observation
- tokens

Email addresses are masked before being written to the audit log.

## Workflow Execution

Run the project:

```bash
python main.py
```

Expected workflow:

```text
Step 1: get_order(1042)

Step 2: check_policy(1042) -> eligible

Step 3: issue_refund -> PENDING APPROVAL
```

The refund is not automatically completed. Human approval is required.

## Running Tests

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
python -m pytest tests -v
```

## Test Results

Total tests: 7

Passed: 7

Failed: 0

Execution time: 0.13 seconds

## Technologies Used

- Python 3.12
- Pytest
- JSON
- JSONL Audit Logging
- Regular Expressions

## Conclusion

The project demonstrates tool registration, schema definitions, risk classification, agent execution, stopping conditions, human approval requirements, and audit trail generation.