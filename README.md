# VoxGuard AI — Voice Agent Safety & Invariant Verification

VoxGuard AI is an AI-powered auditing framework designed to evaluate autonomous voice-agent conversations for policy violations, safety invariant breaches, personally identifiable information (PII) exposure, and operational risk.

It provides a Streamlit dashboard for reviewing conversations, identifying violations, calculating risk scores, and maintaining audit history.

---

## Application Screenshots

### 1. Dashboard Overview

The main dashboard provides an overview of audit activity, flagged conversations, safe conversations, average risk scores, and visual analytics.

![alt text](screenshots/dashboard.png)

### 2. Conversation Audit

Allows users to submit conversation transcripts and inspect policy violations, invariant breaches, PII findings, and calculated risk scores.

![alt text](screenshots/conversation-audit.png)

### 3. Demo Mode

Provides sample conversation scenarios to demonstrate how VoxGuard identifies unsafe voice-agent behavior.

![alt text](screenshots/demo-mode.png)

### 4. Audit History

Displays previously saved audit records, including their status, risk score, severity, and timestamps. Supports exporting audit data.

![alt text](screenshots/audit-history.png)

### 5. PDF Audit Report

Generates downloadable PDF reports containing audit summaries and detailed violation findings.

![alt text](screenshots/pdf-report.png)

---

## Key Features

- **Policy Violation Detection:** Identifies unsafe or unauthorized agent responses.
- **Invariant Verification:** Checks authentication and transaction-confirmation requirements.
- **PII Detection:** Detects sensitive information such as phone numbers, email addresses, and account numbers.
- **Risk Scoring:** Assigns weighted risk scores and severity levels.
- **Audit Dashboard:** Displays audit statistics, risk distribution, and violation trends.
- **Demo Mode:** Provides sample conversations for testing.
- **Audit History:** Stores audit reports using SQLite.
- **PDF Reports:** Generates downloadable audit reports.
- **CSV and JSON Export:** Supports exporting audit history.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and auditing logic |
| Streamlit | Interactive dashboard |
| Pandas | Data processing |
| Plotly | Data visualization |
| SQLite | Audit history persistence |
| ReportLab | PDF report generation |
| Pytest | Automated testing |
| Docker | Containerization |

## Project Structure

```text
voxguard-ai/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── SUBMISSION.md
│
├── screenshots/
│   ├── dashboard.png
│   ├── conversation-audit.png
│   ├── demo-mode.png
│   ├── audit-history.png
│   └── pdf-report.png
│
├── src/
│   ├── preprocessing.py
│   ├── policy_engine.py
│   ├── invariant_checker.py
│   ├── pii_detector.py
│   ├── risk_scorer.py
│   ├── simulator.py
│   ├── database.py
│   ├── auditor.py
│   └── pdf_report.py
│
├── tests/
│   ├── test_policy.py
│   ├── test_invariants.py
│   ├── test_pii.py
│   ├── test_risk.py
│   └── test_auditor.py
│
└── data/
    └── sample_conversations.json
```

## System Architecture

VoxGuard follows a modular conversation-auditing pipeline.

![alt text](screenshots/system-architecture.png)

### Auditing Workflow

1. **Conversation Input:** Accepts a voice-agent conversation transcript.
2. **Preprocessing:** Prepares conversation data for analysis.
3. **Policy Engine:** Identifies policy violations and unsafe responses.
4. **Invariant Checker:** Verifies authentication and transaction-confirmation conditions.
5. **PII Detector:** Identifies potential exposure of sensitive information.
6. **Risk Scorer:** Calculates a weighted risk score.
7. **Audit Report:** Combines findings into a structured report.
8. **Database Persistence:** Saves audit results for future review.

## Risk Scoring

The risk engine assigns severity weights to identified violations.

| Severity | Weight |
|---|---:|
| Critical | 40 |
| High | 25 |
| Medium | 10 |
| Low | 5 |

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0–19 | Low |
| 20–49 | Medium |
| 50–79 | High |
| 80–100 | Critical |

The final risk score is capped at 100. Overlapping findings are deduplicated by category to reduce double-counting.

## Installation and Execution

### Prerequisites

- Python
- Docker Desktop (for Docker execution)
- Git (for repository management)

### Option 1: Run Using Docker (Recommended)

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd voxguard-ai
```

**Step 2: Build the Docker image**

```bash
docker build -t voxguard-ai .
```

**Step 3: Run the container**

Windows PowerShell:

```powershell
$DataPath = (Resolve-Path .\data).Path

docker run -d --name voxguard-container -p 8501:8501 --mount "type=bind,source=$DataPath,target=/app/data" voxguard-ai
```

**Step 4: Open the application**

Visit:

http://localhost:8501

**Step 5: Stop the application**

```bash
docker stop voxguard-container
```

### Option 2: Run Locally

**Step 1: Create and activate a virtual environment**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Step 2: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 3: Launch the dashboard**

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

The current test suite contains **16 passing tests** covering:

- Policy violation detection
- Safety invariant verification
- PII detection
- Risk scoring
- Integrated conversation auditing


## Performance Benchmark

VoxGuard AI was evaluated using a reproducible local benchmark of its core `audit_conversation()` function.

### Benchmark Environment

- Operating System: Windows 11
- Python Version: 3.14.5
- Total measured audit executions: 1,000
- Warm-up executions: 20

### Measured Results

| Metric | Result |
|---|---:|
| Total execution time | 0.0164 seconds |
| Average latency | 0.0159 ms |
| Median latency | 0.0155 ms |
| P95 latency | 0.0176 ms |
| Throughput | 60,791.75 audits/second |

### Benchmark Scope

The benchmark measures the in-process execution time of the core conversation auditing function. It excludes database operations, PDF generation, network communication, and Streamlit rendering.

These results represent a local prototype benchmark and should not be interpreted as proof of production capacity for 100,000 daily calls.

![alt text](screenshots/benchmark-results.png)

## Scalability Considerations

The current implementation is a functional prototype for conversation-level auditing. It has not yet been empirically validated for 100,000 daily calls.

A production-scale deployment could introduce:

- Asynchronous conversation processing
- Distributed auditing workers
- Queue-based ingestion
- Horizontally scalable databases
- Batch processing
- Centralized monitoring and alerting

These improvements would help support higher throughput and concurrent audit workloads.

## Limitations

- Current detection logic is primarily rule-based.
- Detection accuracy depends on implemented rules and test coverage.
- Context-dependent violations may require more advanced semantic analysis.
- Production-scale throughput and latency have not yet been established.
- SQLite is suitable for the current prototype but may become a bottleneck under high concurrent workloads.

## Security Considerations

- Use synthetic conversations for testing and demonstration.
- Avoid uploading real customer information or credentials.
- Sensitive values should not be exposed in audit findings.
- Production deployment requires stronger access controls, encryption, retention policies, and monitoring.

## Future Enhancements

- Integration with live voice-agent platforms.
- Real-time streaming conversation auditing.
- Advanced semantic and contextual safety analysis.
- Distributed processing for large-scale workloads.
- Automated alerts for critical violations.
- Advanced audit analytics and monitoring.

## Project Information

**Project:** VoxGuard AI  
**Domain:** AI Safety, Voice Agents, Compliance and Invariant Verification  
**Institution:** VIT Chennai  
**Developed for:** Yubi Hackathon

---

*VoxGuard AI aims to make autonomous voice agents safer through explainable policy auditing, invariant verification, and risk-based monitoring.*