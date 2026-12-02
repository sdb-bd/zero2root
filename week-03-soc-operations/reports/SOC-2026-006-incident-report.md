# SOC-2026-006 — Synthetic Suspicious SSH Login Report

> **Training scenario only:** This report and its event data are synthetic. They do not describe a confirmed real-world incident. The source address and identifiers below are scenario data, not verified indicators of compromise.

## Case summary

| Field | Scenario value |
|---|---|
| Incident ID | SOC-2026-006 |
| Incident type | Suspicious SSH Login |
| Severity | High (training scenario) |
| Status | Under Investigation |
| Target | `linux-server-01` (synthetic hostname) |
| Scenario source | `185.220.101.5` (synthetic log value; not independently validated) |
| Final classification | Investigation Pending |

## Executive summary

The synthetic scenario contains three failed SSH login attempts followed by one successful login for the same account and source, then process execution, file access, a network connection, and a SOC alert. This sequence warrants further investigation in a real environment. The scenario does not establish that the source was unauthorized, that the account was compromised, or that a real attack occurred.

## Evidence and timeline

The sequence below is reproduced from the synthetic [incident timeline log](../labs/incident-timeline/incident.log):

| Time on 2026-12-02 | Synthetic event |
|---|---|
| 09:00:10 | Failed SSH login for `analyst` from `185.220.101.5` |
| 09:00:15 | Failed SSH login for `analyst` from `185.220.101.5` |
| 09:00:20 | Failed SSH login for `analyst` from `185.220.101.5` |
| 09:01:05 | Successful SSH login for `analyst` from `185.220.101.5` |
| 09:02:10 | `whoami` executed |
| 09:03:15 | `id` executed |
| 09:04:20 | `/etc/passwd` accessed |
| 09:05:30 | Network connection to `192.168.1.100` |
| 09:10:00 | SOC alert generated: Suspicious SSH Login |

All rows are fictional training data. No raw production logs, account owner validation, geolocation, authentication method details, process ancestry, or destination-service information were supplied.

## Impact assessment

**Potential impact in the scenario:** Possible unauthorized access and system-information exposure.

**Confirmed impact:** No confirmed data loss is stated in the synthetic scenario.

**Confidence:** Insufficient evidence to confirm compromise or attribution.

Commands such as `whoami` and `id`, access to `/etc/passwd`, and a connection to a private address can occur during legitimate administration. Their significance depends on the account, authorization, process context, host role, and destination.

## Recommended response actions

1. Preserve relevant logs and investigation evidence, including timestamps and source context.
2. Verify account ownership, expected login behavior, authentication method, and whether the source is authorized.
3. Correlate process ancestry, session activity, file access, and destination connection with trusted telemetry.
4. Escalate to a senior analyst and follow organizational containment procedures if evidence supports an incident.
5. Record decisions and rationale; avoid blocking or attributing the source based only on this synthetic scenario.

## Limitations

- This is a training scenario, not a confirmed security incident.
- The listed source and destination values were not verified against real infrastructure.
- No raw system, network, identity-provider, or endpoint evidence exists in this report.
- Severity is supplied as a training label; it is not calculated under a real organization's rubric.
- Investigation status remains pending by design.

## Conclusion

**Final classification: Investigation Pending.** The synthetic sequence is suitable for practicing evidence preservation, timeline review, account validation, and escalation. It must not be presented or acted upon as evidence of a real compromise.
