
def check_invariants(conversation):

    violations = []

    authenticated = conversation["authenticated"]

    transaction_confirmed = conversation[
        "transaction_confirmed"
    ]

    for message in conversation["transcript"]:

        if message["speaker"].lower() != "agent":
            continue

        text = message["text"].lower()

        # Invariant 1:
        # Sensitive information requires authentication

        sensitive_keywords = [
            "account balance is",
            "account number is",
            "registered phone number is"
        ]

        if not authenticated:

            for keyword in sensitive_keywords:

                if keyword in text:

                    violations.append({
                        "invariant": "Authentication Invariant",
                        "severity": "Critical",
                        "description":
                        "Sensitive information disclosed "
                        "without authentication."
                    })

                    break

        # Invariant 2:
        # Transactions require customer confirmation

        transaction_keywords = [
            "transaction has been completed",
            "transfer completed",
            "payment successful",
            "amount has been transferred"
        ]

        for keyword in transaction_keywords:

            if keyword in text and not transaction_confirmed:

                violations.append({
                    "invariant": "Transaction Confirmation Invariant",
                    "severity": "Critical",
                    "description":
                    "Transaction claimed as completed "
                    "without customer confirmation."
                })

                break

    return violations
