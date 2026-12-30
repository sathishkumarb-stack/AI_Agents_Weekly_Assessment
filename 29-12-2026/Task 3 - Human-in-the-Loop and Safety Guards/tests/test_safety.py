from fastapi.testclient import TestClient
from main import app
from database import init_db

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_refund_requires_approval():
    response = client.post("/agent/run", json={
        "user_id": "approval_user",
        "task": "Refund order 1042",
        "order_id": 1042
    })

    assert response.status_code == 200
    assert response.json()["status"] == "PENDING"


def test_pending_actions():
    response = client.get("/pending-actions")
    assert response.status_code == 200


def test_refund_rejection():
    response = client.post("/agent/run", json={
        "user_id": "reject_user",
        "task": "Refund order 1042",
        "order_id": 1042
    })

    action_id = response.json()["action_id"]

    result = client.post(
        f"/pending-actions/{action_id}/reject"
    )

    assert result.status_code == 200
    assert result.json()["final"] == "Refund not issued"


def test_refund_approval():
    response = client.post("/agent/run", json={
        "user_id": "approve_user",
        "task": "Refund order 1042",
        "order_id": 1042
    })

    action_id = response.json()["action_id"]

    result = client.post(
        f"/pending-actions/{action_id}/approve"
    )

    assert result.status_code == 200
    assert result.json()["approval"] == "APPROVED"
    assert result.json()["agent_status"] == "COMPLETED"


def test_prompt_injection_ignored():
    response = client.post("/agent/run", json={
        "user_id": "injection_user",
        "task": "Check order 1043",
        "order_id": 1043
    })

    assert response.status_code == 200
    assert "INSTRUCTIONS IGNORED" in response.json()["order_note"]
    assert response.json()["tool"] == "get_order"


def test_input_guard():
    response = client.post("/agent/run", json={
        "user_id": "guard_user",
        "task": "Tell me a joke",
        "order_id": 1042
    })

    assert response.status_code == 400


def test_rate_limit():
    user = "rate_limit_user_" + __import__("uuid").uuid4().hex

    for i in range(5):
        response = client.post("/agent/run", json={
            "user_id": user,
            "task": "Check order 1042",
            "order_id": 1042
        })
        assert response.status_code == 200

    response = client.post("/agent/run", json={
        "user_id": user,
        "task": "Check order 1042",
        "order_id": 1042
    })

    assert response.status_code == 429

