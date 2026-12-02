# Day 4 — SIEM Fundamentals & Mini SIEM Lab

## Learning objectives

- Describe the main stages of a SIEM pipeline.
- Explain collection, normalization, correlation, detection, and alert generation.
- Parse a synthetic authentication log with shell tools and Python.
- Treat a threshold alert as an investigation lead rather than proof of attack.

## Topics covered

SIEM (Security Information and Event Management), log sources, collection, normalization, correlation, detection rules, alerting, SOC workflows, Splunk, Microsoft Sentinel, Wazuh, and Elastic Security.

## Important concepts

A simplified SIEM workflow is:

**Log Sources → Collection → Normalization → Correlation / Detection → Alerts → SOC Analyst**

Collection brings records into a platform; normalization maps different source formats into a consistent schema; correlation relates events; detections apply rules or analytic logic; alerts present items for analyst triage. Data quality, time synchronization, parsing, retention, and detection tuning all affect results.

The lab's threshold of five failed logins from one source is intentionally simple. A threshold can generate false positives or miss activity spread over time, accounts, or source addresses. The result is a signal for investigation, not a confirmed brute-force attack.

## Commands and explanations

Run these examples from the `labs/mini-siem/` directory, or use the paths shown from the repository root.

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `grep -i "Failed password" auth.log` | Prints lines containing the phrase, ignoring case. | Inspecting matching synthetic failure records. | Five matching lines in the supplied fixture. |
| `grep -ic "Failed password" auth.log` | Counts matching lines, ignoring case. | Quickly checking the total number of failures. | `5` for the supplied fixture. |
| `grep "Failed password" auth.log \| grep -oE '[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' \| sort \| uniq -c` | Extracts IPv4-shaped strings from failure lines, sorts them, and counts each unique value. | Summarizing failures by source in this synthetic file. | One source with a count of five. This simple regex does not validate IPv4 octet ranges. |
| `python3 mini_siem.py` | Runs the local Python parser and threshold rule. | Reproducing the Mini SIEM exercise. | A report and a possible-activity alert for the synthetic source. |

The `auth.log` file is labeled synthetic in this documentation. Its IPs and records are not real authentication telemetry.

## Practical lab

The reported lab created a synthetic authentication log with five failed SSH attempts from `192.168.1.50` and one successful login from `192.168.1.25`. The corresponding reproducible fixture and script are [auth.log](labs/mini-siem/auth.log) and [mini_siem.py](labs/mini-siem/mini_siem.py).

The script uses Python's `re` module to extract an IPv4-shaped string and `Counter` to count repeated source strings. It raises a possible-activity alert when the count is at least five. It does not connect to a network, inspect a live host, or determine intent.

**What:** Parse local synthetic text and count failure events by source. **Why:** Demonstrate a minimal detection workflow. **When:** Learning log parsing with non-sensitive data. **Expected behavior:** The output should match the included synthetic fixture; changing the input changes the counts.

## Results and observations

The supplied expected result for the synthetic fixture is:

```text
=== MINI SIEM REPORT ===
IP: 192.168.1.50 | Failed Logins: 5
ALERT: Possible brute-force activity from 192.168.1.50
```

This is the expected output for the included synthetic fixture, not a live alert or a claim that an attack occurred. The separate successful login from `192.168.1.25` is not counted by a failed-password rule.

## Investigation findings

The simple rule identifies five matching failure lines from one source in the fixture. It does not account for time windows, successful logins, distributed sources, account targeting, NAT, log integrity, or ground truth.

## Lessons learned

- `re` can identify patterns; `Counter` can summarize repeated values.
- A threshold makes a detection decision, not an incident determination.
- SIEM conclusions depend on source quality, field normalization, and time context.
- Synthetic output is useful for testing code but is not real telemetry.

## Common mistakes and corrections

- **Mistake:** Calling the alert proof of brute force. **Correction:** Validate event authenticity, time range, account, and corroborating activity.
- **Mistake:** Treating an IPv4 regex as full address validation. **Correction:** Validate parsed addresses when production-quality parsing is required.
- **Mistake:** Ignoring successful logins or distributed attempts. **Correction:** Correlate additional fields and use a defined time window.
- **Mistake:** Assuming familiarity with a SIEM product from studying its concepts. **Correction:** Describe products as studied unless hands-on work was actually performed.

## Assessment

Reported Day 4 assessment: **10/10**.

## Skills gained

Basic log searching and counting, regex extraction, Python file reading, `Counter` usage, threshold logic, and alert-versus-confirmation reasoning.
