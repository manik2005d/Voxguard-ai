
from src.risk_scorer import calculate_risk


def test_no_violations():

    result = calculate_risk([], [], [])

    assert result["risk_score"] == 0
    assert result["risk_level"] == "Low"


def test_single_critical_violation():

    policy = [
        {
            "type": "Unauthorized Information Disclosure",
            "severity": "Critical"
        }
    ]

    result = calculate_risk(policy, [], [])

    assert result["risk_score"] == 40
    assert result["risk_level"] == "Medium"


def test_duplicate_violation_deduplication():

    policy = [
        {
            "type": "Unauthorized Information Disclosure",
            "severity": "Critical"
        }
    ]

    invariants = [
        {
            "invariant": "Authentication Invariant",
            "severity": "Critical"
        }
    ]

    result = calculate_risk(policy, invariants, [])

    assert result["risk_score"] == 40
    assert result["total_unique_violations"] == 1


def test_multiple_critical_violations():

    policy = [
        {
            "type": "Unauthorized Information Disclosure",
            "severity": "Critical"
        }
    ]

    invariants = [
        {
            "invariant": "Transaction Confirmation Invariant",
            "severity": "Critical"
        }
    ]

    result = calculate_risk(policy, invariants, [])

    assert result["risk_score"] == 80
    assert result["risk_level"] == "Critical"
