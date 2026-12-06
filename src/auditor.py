
from src.policy_engine import analyze_policy
from src.invariant_checker import check_invariants
from src.pii_detector import detect_pii
from src.risk_scorer import calculate_risk


def audit_conversation(conversation):

    policy_results = analyze_policy(conversation)
    invariant_results = check_invariants(conversation)
    pii_results = detect_pii(conversation)

    risk_results = calculate_risk(
        policy_results,
        invariant_results,
        pii_results
    )

    total_findings = (
        len(policy_results)
        + len(invariant_results)
        + len(pii_results)
    )

    report = {
        "conversation_id": conversation.get("id"),
        "status": "SAFE" if total_findings == 0 else "FLAGGED",
        "policy_violations": policy_results,
        "invariant_violations": invariant_results,
        "pii_findings": pii_results,
        "risk_score": risk_results["risk_score"],
        "risk_level": risk_results["risk_level"],
        "total_unique_violations": risk_results["total_unique_violations"]
    }

    return report
