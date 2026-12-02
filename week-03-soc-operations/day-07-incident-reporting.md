# Day 7 — SOC Reporting & Final Assessment

## Learning objectives

- Structure an incident report for analyst handoff.
- Separate evidence, interpretation, impact, severity, and response recommendations.
- State the status and confidence of a synthetic investigation accurately.
- Document assessment completion without inventing a score.

## Topics covered

Incident classification, severity, evidence documentation, timeline, impact assessment, response recommendations, escalation, and final assessment questions.

## Important concepts

A useful report makes it possible for another analyst to understand what was observed, what remains uncertain, and what should happen next. A report should identify scope, status, severity rationale, evidence, timeline, impact, and recommendations. **Severity** describes potential or assessed impact under an organization's rubric; it is not the same as confidence that malicious activity occurred.

For a synthetic case, labels such as **High (training scenario)** and **Under Investigation** represent the exercise's assumptions and status only. **Investigation Pending** means additional evidence is needed; it is not a final confirmation of compromise.

## Commands and explanations

No command was specified for the report-writing assessment. Reporting can use sanitized excerpts from authorized evidence, but sensitive identifiers should be minimized and protected. Do not paste credentials, tokens, private personal data, or unredacted logs into a public report.

## Practical lab

The learner created synthetic report **SOC-2026-006** for a suspicious SSH login scenario. The structured report is available at [SOC-2026-006 — Incident report](reports/SOC-2026-006-incident-report.md).

The report records a training severity of High, status Under Investigation, three failed SSH attempts, one successful login, later process/file/network activity, and a SOC alert. It recommends evidence preservation, account/source validation, and escalation/containment according to organizational policy.

**What:** Convert the scenario and timeline into a concise handoff document. **Why:** Enable a reviewer to assess evidence, uncertainty, and next steps. **When:** At triage or escalation in an authorized workflow. **Expected behavior:** A reader can distinguish synthetic facts from conclusions and recommendations.

## Results and observations

The synthetic report's final classification is **Investigation Pending**. Its impact statement is possible unauthorized access and system-information exposure, with no confirmed data loss in the scenario. It does not state that a real attack occurred.

## Investigation findings

The available scenario supports continued investigation, not final attribution or confirmation. Recommendations are procedural training guidance and should not replace an organization's incident-response plan or decision authority.

## Lessons learned

- Put status, severity, and scope near the top of a handoff.
- Label synthetic material prominently.
- Separate observed events from impact hypotheses.
- Recommend preservation and validation before unsupported conclusions.

## Common mistakes and corrections

- **Mistake:** Presenting a training scenario as a real incident. **Correction:** Label the case and all data as synthetic.
- **Mistake:** Treating severity as proof. **Correction:** Explain the scenario's severity label and confidence separately.
- **Mistake:** Omitting uncertainty or missing evidence. **Correction:** Record limitations and unresolved questions.
- **Mistake:** Giving containment instructions without authority or policy context. **Correction:** Escalate and follow the organization's response plan.

## Assessment

Reported Day 7 assessment: completed. Four answer outcomes were supplied:

| Question | Reported answer |
|---|---|
| Q1 | Investigation Pending |
| Q2 | High |
| Q3 | Under Investigation |
| Q4 | Preserve evidence, investigate account activity, and escalate/contain according to policy |

No numerical Day 7 score or overall Week 3 final score was provided; none is inferred.

## Skills gained

Incident-report organization, evidence and inference separation, status/severity communication, response recommendation writing, and clear documentation of assessment limits.
