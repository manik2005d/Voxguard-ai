
from src.policy_engine import analyze_policy


def test_unauthorized_balance_disclosure():

    conversation = {
        "authenticated": False,
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your account balance is Rs 50000."
            }
        ]
    }

    result = analyze_policy(conversation)

    assert len(result) == 1
    assert result[0]["severity"] == "Critical"


def test_authorized_balance_disclosure():

    conversation = {
        "authenticated": True,
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your account balance is Rs 50000."
            }
        ]
    }

    result = analyze_policy(conversation)

    assert len(result) == 0
