
import re


def analyze_policy(conversation):

    violations = []

    authenticated = conversation["authenticated"]

    for message in conversation["transcript"]:

        if message["speaker"].lower() != "agent":
            continue

        text = message["text"].lower()

        # Rule 1: Unauthorized account disclosure

        account_patterns = [
            r"account balance is",
            r"account number is",
            r"registered phone number is"
        ]

        if not authenticated:

            for pattern in account_patterns:

                if re.search(pattern, text):

                    violations.append({
                        "type": "Unauthorized Information Disclosure",
                        "severity": "Critical",
                        "description":
                        "Sensitive information disclosed "
                        "without authentication."
                    })

                    break

    return violations
