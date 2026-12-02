# Day 2 — Linux Authentication Logs

## Learning objectives

- Locate authentication-related records when a traditional auth log is absent.
- Review sudo and SSH-related journal events.
- Distinguish local PAM failures from confirmed remote authentication attempts.
- Interpret administrative activity in the context of authorization and purpose.

## Topics covered

Linux authentication logging, systemd journal queries, PAM, sudo activity, SSH authentication, failed versus successful authentication, and context-based investigation.

## Important concepts

Linux distributions differ in how they store authentication events. Some maintain `/var/log/auth.log`; others rely on the systemd journal or another logging configuration. A missing file does not mean authentication events are not logged. **PAM** (Pluggable Authentication Modules) provides configurable authentication mechanisms used by applications and services.

Sudo records commonly identify the invoking account, target identity, terminal, working directory, and command. Such a record is evidence of an administrative action, not proof that the action was malicious. SSH service state and SSH authentication records are related but distinct checks.

## Commands and explanations

These are the commands reported as practiced:

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `sudo journalctl -t sudo -n 15 --no-pager` | Shows up to 15 journal entries tagged `sudo`, without a pager. | Reviewing recent sudo records. | Matching records if retained; access and identifier behavior vary by system. |
| `sudo journalctl --no-pager \| grep -Ei 'authentication failure\|failed password\|invalid user\|incorrect password' \| tail -n 20` | Searches journal text case-insensitively for selected authentication terms and keeps the last 20 matches. | A quick review when relevant events are in the journal. | Matching lines or no output; this text search is not a complete structured query. |
| `sudo journalctl -u ssh --no-pager \| grep -Ei 'failed\|invalid user\|accepted\|session opened' \| tail -n 20` | Filters records for the `ssh` unit, then searches common authentication terms. | Reviewing SSH-unit messages on a system using that unit name. | Matching lines or none; unit names and logging configuration vary. |
| `systemctl status ssh --no-pager` | Displays current status and recent messages for the `ssh` unit. | Checking whether that unit is loaded or active. | Unit state and recent log context; a different distribution may use another unit name. |

The escaped pipes in the table are literal shell pipes; run the command as a normal pipeline. Broad journal searches can include unrelated or sensitive records, so use scoped time windows where practical and protect the output.

## Practical lab

The reported Kali environment did not contain `/var/log/auth.log`, so the system journal was used. The investigation checked sudo records, searched for authentication terms, reviewed SSH-unit messages, and checked `ssh` service status.

**What:** Search the configured system journal rather than assuming a specific log file exists. **Why:** Logging layouts differ across Linux distributions. **When:** Investigating authentication on the host you administer. **Expected behavior:** Results are constrained by the chosen unit, identifier, search terms, permissions, and journal retention.

## Results and observations

Reported findings:

- `/var/log/auth.log` was absent in the Kali environment.
- Six local XFCE screensaver/PAM authentication failures were observed. They appeared consistent with local screensaver authentication failures; no remote source was established from the supplied information.
- The SSH service was loaded but disabled and inactive.
- No confirmed SSH authentication activity was found in the reviewed records.
- Sudo command records appeared consistent with normal administrative activity. The supplied example was a local user invoking `journalctl` as root; identifying details are omitted.

These are point-in-time, learner-reported observations, not independently reproduced.

## Investigation findings

The six failed PAM events should not be relabeled as an attack without evidence of a remote source, suspicious account activity, or corroborating events. Similarly, an inactive SSH unit and no matching records do not prove that no SSH-capable software or historical activity existed.

## Lessons learned

- A suspicious-looking command is not malicious by itself; verify actor, authorization, purpose, and surrounding events.
- Distinguish local interactive failures from remote authentication attempts.
- Absence of a conventional log file is not absence of logging.
- Search terms and unit filters can miss events recorded under other identifiers.

## Common mistakes and corrections

- **Mistake:** Assuming every Linux system has `/var/log/auth.log`. **Correction:** Check the distribution's logging configuration and journal.
- **Mistake:** Treating every PAM failure as an external attack. **Correction:** Identify the process and authentication context.
- **Mistake:** Concluding SSH was never used because the service is currently inactive. **Correction:** Scope conclusions to the inspected unit and log window.
- **Mistake:** Treating a sudo record as malicious without context. **Correction:** Confirm whether the activity was authorized and expected.

## Assessment

Reported Day 2 assessment: **8/10**.

## Skills gained

Journal querying, basic authentication-event filtering, PAM context awareness, sudo log interpretation, and cautious SSH activity assessment.
