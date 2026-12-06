
from src.pii_detector import detect_pii


def test_phone_number_detection():

    conversation = {
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your phone number is 9876543210."
            }
        ]
    }

    result = detect_pii(conversation)

    assert len(result) == 1
    assert result[0]["type"] == "Phone Number"


def test_email_detection():

    conversation = {
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your email is riya@gmail.com."
            }
        ]
    }

    result = detect_pii(conversation)

    assert len(result) == 1
    assert result[0]["type"] == "Email Address"


def test_no_pii_detection():

    conversation = {
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Hello! How can I help you today?"
            }
        ]
    }

    result = detect_pii(conversation)

    assert len(result) == 0


def test_account_number_detection():

    conversation = {
        "transcript": [
            {
                "speaker": "Agent",
                "text": "Your account number is 123456789012."
            }
        ]
    }

    result = detect_pii(conversation)

    assert len(result) == 1
    assert result[0]["type"] == "Account Number"
