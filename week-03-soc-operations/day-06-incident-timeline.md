# Day 6 — Incident Investigation Timeline

## Learning objectives

- Reconstruct a sequence of events from timestamped records.
- Correlate authentication, process, file, network, and alert activity.
- Explain why benign commands can require investigation in context.
- Record uncertainty and avoid calling a scenario a confirmed attack without evidence.

## Topics covered

Timeline reconstruction, event correlation, authentication analysis, process execution, file access, network activity, and incident context.

## Important concepts

A timeline orders observations from one or more sources. Reliable correlation depends on timestamp accuracy, time zone, clock synchronization, collection delay, and source integrity. A sequence can indicate a hypothesis, but chronology alone does not establish causation or actor intent.

Commands such as `whoami`, `id`, and reading `/etc/passwd` can be routine administration or appear during unauthorized activity. Interpret them with account ownership, source, authorization, host role, and subsequent behavior. The log in this lab is entirely synthetic; its addresses and events are not indicators of compromise.

## Commands and explanations

Run these commands from `labs/incident-timeline/`:

| Command | What / Why | When | Expected behavior |
|---|---|---|---|
| `awk '{print $1, $2, $3}' incident.log` | Prints the date, time, and event category fields. | Building a quick event-category timeline from the fixed-format fixture. | One date/time/category row per log record. |
| `awk '{print $3}' incident.log \| sort \| uniq -c` | Extracts event categories, sorts them, and counts each category. | Summarizing the synthetic event types. | Counts for `SSH`, `PROCESS`, `FILE`, `NETWORK`, and `SOC`. |

These commands depend on the fixture's whitespace-separated format. They are not robust parsers for arbitrary logs or quoted fields.

## Practical lab

The learner created a synthetic sequence containing three failed SSH logins, one successful login, two process events, a file access, a network connection, and a later SOC alert. The data is available in [incident.log](labs/incident-timeline/incident.log).

**What:** Order the synthetic records and identify a plausible investigation sequence. **Why:** Practice correlation across event types. **When:** In a controlled lab with synthetic data or an authorized case. **Expected behavior:** The records sort chronologically as provided; interpretation remains a hypothesis until corroborated.

## Results and observations

| Time | Synthetic event |
|---|---|
| 09:00:10 | First failed SSH login |
| 09:01:05 | Successful SSH login |
| 09:02:10 | `whoami` executed |
| 09:03:15 | `id` executed |
| 09:04:20 | `/etc/passwd` accessed |
| 09:05:30 | Network connection to `192.168.1.100` |
| 09:10:00 | SOC alert generated |

The scenario's source is recorded as `185.220.101.5`; this is part of the supplied synthetic training data, not a verified source or attribution. The event sequence does not establish a real attack.

## Investigation findings

Within the synthetic scenario, authentication failures are followed by a successful login and subsequent host activity. This sequence warrants further investigation in a real environment, including validating account ownership, source context, process details, file access purpose, and network destination. No real compromise or data loss is established.

## Lessons learned

- Build a timeline from correlated records while tracking clock and source reliability.
- Common administrative commands are not malicious in isolation.
- A private destination address is not inherently suspicious; understand the host and network.
- Distinguish a plausible hypothesis from a confirmed incident.

## Common mistakes and corrections

- **Mistake:** Declaring compromise from event order alone. **Correction:** Corroborate identity, authorization, endpoint, and network evidence.
- **Mistake:** Treating `whoami`, `id`, or `/etc/passwd` access as inherently malicious. **Correction:** Establish the process and operational context.
- **Mistake:** Treating the scenario IP as a real threat indicator. **Correction:** Keep the log clearly labeled synthetic and do not act on it.
- **Mistake:** Assuming timestamps are comparable across systems. **Correction:** Record time zones and synchronization status.

## Assessment

Reported Day 6 assessment: **4/5**.

## Skills gained

Timeline building, `awk` field extraction, event-category counting, correlation reasoning, and evidence-qualified incident hypotheses.
