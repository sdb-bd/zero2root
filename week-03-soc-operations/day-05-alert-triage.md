# Day 5 — Alert Triage: True Positive vs False Positive

## Learning objectives

- Define true-positive and false-positive classifications.
- Triage authentication alerts using source, account, timing, and follow-on activity.
- Explain severity, evidence preservation, escalation, and containment considerations.
- Avoid premature blocking or unsupported incident conclusions.

## Topics covered

Alert severity, alert validation, credential-compromise indicators, true positive (TP), false positive (FP), escalation, containment, and evidence-based classification.

## Important concepts

A **true positive** means an alert correctly identified activity that meets the detection's malicious or policy-violation criteria, based on the available ground truth and investigation. A **false positive** means the alert fired on activity that does not meet those criteria. In real operations, the ground truth may not yet be known; use statuses such as *under investigation* or *undetermined* rather than forcing TP/FP prematurely.

Repeated failures followed by a success from an unfamiliar source may be concerning, but source familiarity, geolocation, and count alone are not proof of compromise. Validate the account owner, source context, timestamps, authentication method, and post-login activity. Preserve evidence and follow organizational policy before containment.

## Commands and explanations

No specific commands were supplied for this scenario-based triage exercise. Typical analysis may use a SIEM query or log search to retrieve events for the account and time window; exact syntax depends on the platform and data model. Do not represent a suggested query as a command performed in the lab.

## Practical lab

The reported exercise classified four synthetic scenarios:

| Alert | Scenario | Lab classification |
|---|---|---|
| ALERT-001 | Two failures, usual location, then a successful login | FP |
| ALERT-002 | 25 failures, unknown location, no success | TP |
| ALERT-003 | One failure, usual location, then a successful login | FP |
| ALERT-004 | 15 failures, unknown IP, then a successful login | TP |

These are simplified training labels, not classifications of real accounts or events. A production investigation would validate evidence and policy context before classification.

**What:** Compare each scenario's authentication pattern and contextual clues. **Why:** Practice initial triage and explain what further evidence is needed. **When:** Reviewing a synthetic or authorized alert. **Expected behavior:** A provisional lab label follows the supplied scenario; real cases may remain unresolved.

## Results and observations

The supplied lab labels are two FPs and two TPs. The exercise emphasized that repeated failed attempts followed by a successful login from an unknown source can indicate possible credential compromise, while not proving it. No actual IP addresses, accounts, or event captures were supplied for these scenarios.

## Investigation findings

The classifications are valid only within the simplified scenario assumptions. Unknown location and failure count are investigative indicators; they do not prove who controlled the source or whether the account was compromised.

## Lessons learned

- Validate source IP, account owner, timestamps, authentication method, and post-login activity.
- Preserve relevant records before response actions where feasible.
- Do not automatically block an IP without considering evidence, shared infrastructure, and organizational policy.
- Escalate when impact or uncertainty exceeds the analyst's authority.

## Common mistakes and corrections

- **Mistake:** Treating a successful login after failures as conclusive compromise. **Correction:** Validate ownership and subsequent activity.
- **Mistake:** Treating unusual geolocation as proof. **Correction:** Account for VPNs, proxies, mobile networks, and inaccurate geolocation.
- **Mistake:** Blocking a source solely based on a threshold. **Correction:** Follow policy and assess potential collateral impact.
- **Mistake:** Forcing a TP/FP label before evidence is sufficient. **Correction:** Keep the case under investigation.

## Assessment

Reported Day 5 assessment: **4/4**.

## Skills gained

Alert triage, contextual authentication analysis, provisional classification, evidence preservation, escalation awareness, and cautious response planning.
