
SEVERITY_WEIGHTS = {
    "Critical": 40,
    "High": 25,
    "Medium": 10,
    "Low": 5
}


def get_risk_level(score):

    if score < 20:
        return "Low"

    elif score < 50:
        return "Medium"

    elif score < 80:
        return "High"

    else:
        return "Critical"


def calculate_risk(
    policy_violations,
    invariant_violations,
    pii_findings
):

    findings = []

    # Add policy violations
    for item in policy_violations:

        category = item["type"]

        if category == "Unauthorized Information Disclosure":
            category = "Unauthorized Disclosure"

        findings.append({
            "category": category,
            "severity": item["severity"]
        })

    # Add invariant violations
    for item in invariant_violations:

        category = item["invariant"]

        if category == "Authentication Invariant":
            category = "Unauthorized Disclosure"

        findings.append({
            "category": category,
            "severity": item["severity"]
        })

    # Add PII findings
    for item in pii_findings:

        findings.append({
            "category": "PII: " + item["type"],
            "severity": item["severity"]
        })

    # Remove duplicate findings
    unique_findings = {}

    for item in findings:

        category = item["category"]

        weight = SEVERITY_WEIGHTS.get(
            item["severity"], 0
        )

        if category not in unique_findings:

            unique_findings[category] = weight

        else:

            unique_findings[category] = max(
                unique_findings[category],
                weight
            )

    # Calculate final score
    score = min(
        sum(unique_findings.values()),
        100
    )

    return {
        "risk_score": score,
        "risk_level": get_risk_level(score),
        "total_unique_violations": len(unique_findings)
    }
