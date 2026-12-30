# Task 4 – Router and Multi-Agent Design

## Objective
Build a router that sends customer requests to one of three specialist agents:
- `refund`
- `order-status`
- `general-info`

The project also demonstrates an orchestrator, parallel sub-tasks, and result aggregation.

## Project structure
```text
Task_4_Router_Multi_Agent/
├── agents/
│   ├── __init__.py
│   ├── refund_agent.py
│   ├── order_status_agent.py
│   └── general_info_agent.py
├── router.py
├── orchestrator.py
├── parallel_tasks.py
├── test_router.py
├── main.py
├── requirements.txt
└── README.md
```

## Setup (Windows PowerShell)
```powershell
python -m venv venv
.env\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the demo
```powershell
python main.py
```

## Run tests
```powershell
python -m pytest -v
```

The test suite contains 9 requests: 3 for each specialist category.
Expected result: **9 passed; routing accuracy = 9/9 = 100%**.

## Routing accuracy
Accuracy = (number of correctly routed requests / total requests) × 100

Accuracy = (9 / 9) × 100 = **100%**

## Six-line explanation: orchestrator and sub-agents
1. The orchestrator receives the customer's request and coordinates the workflow.
2. The router identifies the request category: refund, order status, or general information.
3. The orchestrator sends the request to the matching specialist sub-agent.
4. Each sub-agent focuses on one responsibility and returns its result.
5. Independent sub-tasks can run in parallel, and the orchestrator aggregates their results.
6. This design is worthwhile when tasks are separable, responsibilities need specialization, or parallel execution reduces response time.

## Parallel execution and aggregation
`parallel_tasks.py` starts two independent tasks concurrently:
- Retrieve the return-policy information.
- Retrieve customer-support hours.

The orchestrator waits for both results and combines them into one answer.

## Concepts demonstrated
- Router pattern
- Specialist agents
- Orchestrator pattern
- Parallel sub-agents
- Result aggregation

## Note
This is a self-contained rule-based demonstration for the assignment. The agent responses and policy details are illustrative, not connected to a real customer database or company policy.
