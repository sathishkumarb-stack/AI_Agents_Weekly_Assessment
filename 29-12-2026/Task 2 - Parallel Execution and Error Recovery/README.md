# Task 2 - Parallel Execution and Error Recovery

## Objective
Implement asynchronous lookup tools, parallel execution,
random failure simulation and bounded retry handling.

## Tools
1. get_order(order_id)
2. get_customer(customer_id)
3. check_policy(order_id)

## Implementation
- Async functions using async and await.
- asyncio.gather() for parallel execution.
- Sequential and parallel performance comparison.
- Random timeout failure simulation.
- Error returned as observation.
- Maximum 2 retries.
- Three independent agent runs.
- Exception handling to prevent agent crashes.

## Performance Results

| Execution | Time |
|---|---:|
| Sequential | 3.03 seconds |
| Parallel | 1.01 seconds |
| Time Saved | 2.02 seconds |

## Error Recovery Results
All three agent runs completed safely.
Randomly selected tools failed with timeout and recovered
successfully on retry 1.

## Testing
Command:
python -m pytest tests -v

Result:
4 passed in 4.17 seconds.

## Run Instructions

Install dependencies:
python -m pip install -r requirements.txt

Run application:
python main.py

Run tests:
python -m pytest tests -v

## Technologies
- Python 3.12
- asyncio
- pytest
- pytest-asyncio
