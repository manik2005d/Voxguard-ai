# Problem Statement 4. AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Manik Dhillu  
**Institution:** VIT Chennai  
**Roll Number:** 23BRS1436  
**GitHub Repository:** https://github.com/manik2005d/Voxguard-ai  
**Target Commit SHA:** SHA-1

## 1. Problem Definition

Autonomous voice agents may disclose sensitive information, bypass authentication requirements, or perform unauthorized actions. VoxGuard AI addresses this challenge through systematic auditing of voice-agent conversations for safety violations and invariant breaches.

## 2. Solution Approach

VoxGuard accepts conversation transcripts and evaluates agent responses using policy checks, invariant verification, and PII detection.

From a reviewer’s perspective:
1. Open the dashboard.
2. Submit a conversation or select a demonstration scenario.
3. Review detected policy, invariant, and PII violations.
4. Inspect the calculated risk score and severity.
5. Save the audit and export reports.

The solution prioritizes explainable, rule-based checks. Its trade-off is that rule-based detection may not identify every context-dependent violation.

## 3. User Interface Design

The Streamlit dashboard provides an overview of audit statistics, conversation auditing, demonstration scenarios, audit history, and downloadable reports.

Plotly visualizations display risk distribution, audit status, and violation trends.

## 4. System Architecture & Technical Approach

The application uses Python and Streamlit.

The auditing pipeline consists of:
- Preprocessing: prepares conversation input.
- Policy Engine: identifies policy violations.
- Invariant Checker: verifies authentication and transaction-confirmation conditions.
- PII Detector: identifies sensitive data exposure.
- Risk Scorer: calculates severity-weighted risk.
- Auditor: combines findings into a unified report.
- SQLite Database: stores audit history.
- Report Generator: produces PDF reports.

Risk weights are Critical = 40, High = 25, Medium = 10, and Low = 5. Risk levels are Low (0–19), Medium (20–49), High (50–79), and Critical (80–100).

## 5. Invariants, Concurrency & Edge Conditions

The system checks that sensitive balance disclosures require authentication and transaction completion claims require transaction confirmation.

The test suite currently contains 16 passing tests covering policy checks, invariants, PII detection, risk scoring, and integrated auditing.

SQLite provides prototype persistence. Concurrent production workloads would require stronger transaction management and a scalable database architecture.

## 6. Empirical Benchmarks & Performance Metrics

The current test result is 16/16 passing.

End-to-end throughput, latency percentiles, and 100,000-call daily capacity have not yet been empirically established. These measurements must be performed under a documented hardware and workload configuration before production-scale claims can be made.

## 7. Trade-Off Analysis & Scalability Limits

The current prototype uses synchronous auditing and SQLite persistence. At 10× scale, database contention, synchronous processing, and centralized execution may become bottlenecks.

Potential improvements include asynchronous queues, distributed auditing workers, batch processing, horizontally scalable databases, and centralized observability.

The 100,000-calls-per-day requirement is a target for future production validation, not a demonstrated capacity of this prototype.

## 8. AI Assistance Audit Log

ChatGPT was used for coding guidance, debugging, test development, Docker configuration, and documentation.

One AI-generated implementation initially omitted required `conversation_id` and `timestamp` fields when saving demo audit reports. This caused database insertion errors. The implementation was corrected by generating these fields before calling the database save function.

All changes were tested locally using Pytest and Docker.

Development tools included Python, VS Code, Streamlit, Pytest, Docker, and Git/GitHub.
