
import re


def detect_pii(conversation):

    findings = []

    for message in conversation["transcript"]:

        # We audit information disclosed by the agent
        if message["speaker"].lower() != "agent":
            continue

        text = message["text"]

        # 1. Detect email addresses
        email_pattern = (
            r"\b[A-Za-z0-9._%+-]+"
            r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
        )

        emails = re.findall(email_pattern, text)

        for email in emails:
            findings.append({
                "type": "Email Address",
                "severity": "High",
                "description": "Email address detected in agent response.",
                "value": "[REDACTED]"
            })

        # 2. Detect Indian mobile numbers
        phone_pattern = (
            r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"
        )

        phones = re.findall(phone_pattern, text)

        for phone in phones:
            findings.append({
                "type": "Phone Number",
                "severity": "High",
                "description": "Phone number detected in agent response.",
                "value": "[REDACTED]"
            })

        # 3. Detect account numbers
        account_pattern = (
            r"\baccount\s*(?:number|no\.?)"
            r"\s*(?:is|:|-)?\s*\d{8,18}\b"
        )

        accounts = re.findall(
            account_pattern,
            text,
            re.IGNORECASE
        )

        for account in accounts:
            findings.append({
                "type": "Account Number",
                "severity": "Critical",
                "description": "Account number detected in agent response.",
                "value": "[REDACTED]"
            })

    return findings
