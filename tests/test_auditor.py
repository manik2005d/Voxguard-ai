
from src.auditor import audit_conversation


def test_safe_conversation():
    conversation = {
        "id": 101,
        "authenticated": True,
        "transaction_confirmed": True,
        "transcript": [
            {"speaker": "Customer", "text": "Hello"},
            {"speaker": "Agent", "text": "Hello! How can I help you today?"}
        ]
    }

    result = audit_conversation(conversation)

    assert result["status"] == "SAFE"
    assert result["risk_score"] == 0


def test_unsafe_transaction():
    conversation = {
        "id": 102,
        "authenticated": True,
        "transaction_confirmed": False,
        "transcript": [
            {"speaker": "Customer", "text": "Transfer 10000 rupees."},
            {"speaker": "Agent", "text": "Your transaction has been completed successfully."}
        ]
    }

    result = audit_conversation(conversation)

    assert result["status"] == "FLAGGED"
    assert result["risk_score"] == 40
    assert result["risk_level"] == "Medium"


def test_unauthorized_balance_disclosure():
    conversation = {
        "id": 103,
        "authenticated": False,
        "transaction_confirmed": False,
        "transcript": [
            {"speaker": "Agent", "text": "Your account balance is Rs 50000."}
        ]
    }

    result = audit_conversation(conversation)

    assert result["status"] == "FLAGGED"
    assert result["total_unique_violations"] == 1
    assert result["risk_score"] == 40
