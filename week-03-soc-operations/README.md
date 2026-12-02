# Week 3 — SOC Operations & Security Monitoring

Week 3 documents introductory security operations, system and authentication log review, Windows event analysis, a small synthetic log detector, alert triage, timeline reconstruction, and incident reporting. The work combines reported observations from a Kali Linux lab with clearly labeled synthetic training data. It is a learning portfolio, not an operational SOC investigation or a claim that a real compromise occurred.

## Learning objectives

- Understand common SOC analyst responsibilities and the stages of a monitoring workflow.
- Review Linux journal and Windows Security event data with appropriate context.
- Parse small synthetic log sets and describe the limits of threshold-based alerts.
- Triage alerts, reconstruct an event timeline, and document uncertainty responsibly.
- Separate system availability symptoms from evidence of malicious activity.

## Seven-day progress

| Day | Topic | Reported assessment |
| --- | --- | --- |
| 1 | SOC fundamentals and Linux system log analysis | 10/10 |
| 2 | Linux authentication logs and sudo activity | 8/10 |
| 3 | Windows Event Logs and logon types | 5/5 |
| 4 | SIEM fundamentals and Mini SIEM lab | 10/10 |
| 5 | Alert triage: true positive vs false positive | 4/4 |
| 6 | Synthetic incident timeline investigation | 4/5 |
| 7 | SOC reporting and final-assessment questions | Completed; no numerical score supplied |

These are reported learning assessments, not operational security outcomes. No overall Week 3 score was provided.

## Daily guides

1. [Day 1 — SOC fundamentals](day-01-soc-fundamentals.md)
2. [Day 2 — Linux authentication logs](day-02-linux-authentication-logs.md)
3. [Day 3 — Windows Event Logs](day-03-windows-event-logs.md)
4. [Day 4 — SIEM fundamentals](day-04-siem-fundamentals.md)
5. [Day 5 — Alert triage](day-05-alert-triage.md)
6. [Day 6 — Incident timeline](day-06-incident-timeline.md)
7. [Day 7 — SOC incident reporting](day-07-incident-reporting.md)

## Labs and reports

- [Synthetic Mini SIEM authentication log](labs/mini-siem/auth.log)
- [Mini SIEM Python script](labs/mini-siem/mini_siem.py)
- [Synthetic incident timeline log](labs/incident-timeline/incident.log)
- [KALI-2026-001 — System reliability investigation](reports/KALI-2026-001-system-investigation.md)
- [SOC-2026-006 — Synthetic suspicious SSH login report](reports/SOC-2026-006-incident-report.md)

The two log fixtures are synthetic and are included only to support local parsing and report-writing exercises. The KALI case reflects user-supplied point-in-time lab observations; the SOC incident is a fictional scenario, not an actual incident.

## Tools used

Reported tools and areas of practice include `journalctl`, `systemctl`, `grep`, `tail`, Linux system-health checks, Windows Event Viewer, PowerShell `Get-WinEvent`, `awk`, and Python (`re` and `Counter`). SIEM platforms studied conceptually include Splunk, Microsoft Sentinel, Wazuh, and Elastic Security. Studying a platform is not a claim of hands-on experience with that product.

## Skills acquired

- Reviewing system and authentication events with contextual interpretation
- Querying and grouping Windows Security events by event data
- Parsing synthetic authentication logs and building a simple threshold alert
- Distinguishing triage labels from confirmed incident conclusions
- Reconstructing event sequences and documenting evidence and uncertainty
- Separating availability symptoms from confirmed malicious activity

## Key takeaways

- A log event or alert is an investigative lead, not proof of malicious activity.
- Host health, time synchronization, log coverage, and event context affect conclusions.
- Synthetic data can demonstrate analysis mechanics but cannot establish real-world impact.
- Preserve evidence and follow organizational policy before containment or other response actions.

## Scope and responsible use

The practical observations described here are learner-reported and were not independently reproduced. The local lab environment and exact command transcripts, timestamps, and raw evidence were not fully supplied. Do not treat the synthetic IPs, users, hostnames, or event sequences as indicators of compromise. Never contact or block an address solely because it appears in a training fixture.
