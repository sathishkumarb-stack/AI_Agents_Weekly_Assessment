# Task 3 - Human-in-the-Loop and Safety Guards

## Overview
A FastAPI-based agent demonstrating human approval,
risk classification, safety guards, prompt injection
defense and rate limiting.

## Features
- READ tools execute automatically.
- WRITE tools execute with notification classification.
- DELETE_SEND tools require human approval.
- Pending actions stored in SQLite.
- Approve and Reject API endpoints.
- Input scope and PII validation.
- Output card number and unsupported claim checks.
- Prompt injection defense for order notes.
- Maximum 5 agent runs per user per hour.

## Tech Stack
- Python 3.12
- FastAPI
- SQLite
- Pytest
- HTTPX

## Installation
pip install -r requirements.txt

## Run Application
python -m uvicorn main:app --reload

## API Documentation
http://127.0.0.1:8000/docs

## Run Tests
python -m pytest tests/test_safety.py -v

## Test Results
8 tests passed.

## Project Structure
- main.py
- database.py
- risk_levels.py
- guards.py
- rate_limiter.py
- tests/test_safety.py
- safety.db

## Concepts
- Risk Levels
- Human-in-the-Loop
- Pending Actions
- Input and Output Guards
- Prompt Injection Defense
- Rate Limiting
