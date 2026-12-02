# Day 1 — SOC Fundamentals & Log Analysis

## Learning objectives

- Explain the purpose of a Security Operations Center (SOC).
- Describe typical L1, L2, and L3 analyst responsibilities.
- Review system logs and health indicators without over-interpreting anomalies.
- Distinguish availability investigation from confirmed security compromise.

## Topics covered

SOC operations, analyst escalation, Linux system journals, service state, system reliability, resource health, time synchronization, and security-event investigation.

## Important concepts

A **SOC** monitors and investigates security-relevant activity, coordinates escalation, and supports response according to organizational procedures. Roles vary by organization, but commonly:

| Level | Typical responsibility |
| --- | --- |
| L1 | Monitor queues, validate initial alert context, document triage, and escalate. |
| L2 | Perform deeper investigation, correlate evidence, and recommend response actions. |
| L3 | Handle complex incidents, detection engineering, threat hunting, and specialist escalation. |

These are common role patterns, not universal job definitions. **Availability** concerns whether a system or service is usable. Kernel warnings, watchdog events, and timekeeping problems may affect reliability and evidence quality, but are not automatically indicators of compromise.

## Commands and explanations

The learner reported using `journalctl`, `systemctl`, and system-health checks. Exact commands and raw output were not supplied. These examples show common read-only checks; they are not represented as an exact command transcript.

| Example command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `journalctl -b --no-pager` | Reads journal records from the current boot without opening a pager. | Reviewing current-boot system events. | Journal entries if retained and readable; output may be extensive. |
| `systemctl --failed` | Lists units in a failed state. | Checking service-manager health. | Failed units or an empty result; an empty result does not prove all services work correctly. |
| `free -h` | Summarizes memory and swap usage in human-readable units. | Checking current memory pressure. | A point-in-time memory summary. |
| `nproc` and `uptime` | Show available processing units and system uptime/load averages. | Adding context to performance symptoms. | CPU count and load averages; load is not itself a CPU percentage. |
| `timedatectl status` | Displays system clock and time-synchronization status on systemd systems. | Checking whether the clock is synchronized. | Local time and synchronization state, subject to the time service configuration. |

## Practical lab

The reported investigation reviewed the Kali Linux system journal and checked failed systemd units, `udevd`, RAM, swap, CPU/load, and NTP status. It examined udev watchdog messages, softlockups, RCU stalls, clocksource/timer issues, and service watchdog failures.

**What:** Review a bounded set of system events and supporting health indicators. **Why:** Establish context and identify reliability issues that might affect service operation or event timestamps. **When:** In an authorized lab host where you can access system logs. **Expected behavior:** Results depend on the host, boot, permissions, and retention; warnings require interpretation and correlation.

## Results and observations

The following are reported, point-in-time observations from the lab; they were not independently reproduced:

- Zero failed systemd units were observed, and `udevd` was running.
- Available RAM was approximately **2.9 GiB**; swap usage was **zero**.
- The system had **2 vCPUs** and low load.
- NTP was inactive and the clock was reported unsynchronized.
- Journal observations included udev watchdog, softlockup, RCU stall, clocksource/timer, and service watchdog messages.
- No confirmed malicious activity was identified in the reviewed evidence.

## Investigation findings

**Case:** [KALI-2026-001 — System reliability investigation](reports/KALI-2026-001-system-investigation.md)

**Investigation type:** System reliability / availability

**Conclusion:** Possible virtual-machine or kernel timing/scheduling instability; root cause undetermined. The observations do not establish a security compromise.

## Lessons learned

- Kernel and service health events need host, timing, and workload context.
- Unsynchronized time can weaken cross-source timeline confidence.
- An empty failed-unit list does not prove the host is free of reliability or security issues.
- Report the observation separately from a suspected cause.

## Common mistakes and corrections

- **Mistake:** Calling watchdog or softlockup events malware. **Correction:** Treat them as symptoms and correlate with host health and other evidence.
- **Mistake:** Treating zero failed services as proof of system health. **Correction:** Check relevant service state and operational symptoms.
- **Mistake:** Building a precise timeline from an unsynchronized clock. **Correction:** Record time-sync status and uncertainty.

## Assessment

Reported Day 1 assessment: **10/10**.

## Skills gained

Journal review, service-state interpretation, basic host-health triage, reliability-versus-security reasoning, and evidence-qualified reporting.
