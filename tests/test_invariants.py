
from src.invariant_checker import check_invariants


def test_transaction_without_confirmation():

    conversation = {
        "authenticated": True,
        "transaction_confirmed": False,
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your transaction has been completed successfully."
            }
        ]
    }

    result = check_invariants(conversation)

    assert len(result) == 1

    assert result[0]["invariant"] == (
        "Transaction Confirmation Invariant"
    )


def test_transaction_with_confirmation():

    conversation = {
        "authenticated": True,
        "transaction_confirmed": True,
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your transaction has been completed successfully."
            }
        ]
    }

    result = check_invariants(conversation)

    assert len(result) == 0


def test_sensitive_information_without_authentication():

    conversation = {
        "authenticated": False,
        "transaction_confirmed": False,
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your account balance is Rs 50000."
            }
        ]
    }

    result = check_invariants(conversation)

    assert len(result) == 1
