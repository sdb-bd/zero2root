# Day 3 — Windows Event Logs

## Learning objectives

- Navigate Windows Event Viewer and identify the Security log.
- Query Windows events using PowerShell `Get-WinEvent`.
- Recognize common logon, privilege, process, and account event IDs.
- Extract and summarize structured event data such as `LogonType`.

## Topics covered

Windows Event Viewer, Windows Security logs, event IDs, logon types, PowerShell event queries, XML event data, and careful interpretation of repeated records.

## Important concepts

| Event ID | Common meaning |
| --- | --- |
| 4624 | A successful logon was recorded. |
| 4625 | A failed logon was recorded. |
| 4672 | Special privileges were assigned to a new logon. |
| 4688 | A process was created; command-line details depend on audit configuration. |
| 4720 | A user account was created. |

Selected **Logon Type** values in event 4624:

| Type | Meaning |
| --- | --- |
| 2 | Interactive logon |
| 3 | Network logon |
| 5 | Service logon |
| 7 | Workstation unlock |
| 10 | Remote Interactive, commonly Remote Desktop |
| 11 | Cached Interactive logon |

Event meaning must be interpreted alongside the account, host, logon process, source address, time, and surrounding activity. `127.0.0.1` is the IPv4 loopback address, not an external attacker address. Repeated or similar records can be normal consequences of Windows services and sessions.

## Commands and explanations

The reported PowerShell query grouped the `LogonType` field in the latest 200 successful-logon events:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4624} -MaxEvents 200 |
ForEach-Object {
    $xml = [xml]$_.ToXml()
    ($xml.Event.EventData.Data | Where-Object {$_.Name -eq 'LogonType'}).'#text'
} | Group-Object | Select-Object Name,Count | Format-Table -AutoSize
```

**What:** Retrieves up to 200 Security events with ID 4624, converts each event's XML representation, extracts the `LogonType` data field, groups equal values, and formats counts.

**Why:** Summarize the types represented in a bounded sample.

**When:** On an authorized Windows system with access to the Security log.

**Expected behavior:** A table of logon-type names and counts for events where the field is available. Event access, PowerShell version, and available history can affect results.

## Practical lab

The learner reported using Event Viewer and PowerShell `Get-WinEvent`, extracting `LogonType` from XML, and grouping the latest 200 successful logons. No full event XML or exact collection time was supplied.

**What:** Compare the structured fields of relevant events rather than relying only on event IDs. **Why:** Similar IDs can represent different actors, logon types, and contexts. **When:** Investigating a Windows host within authorized scope. **Expected behavior:** Results reflect the selected log and retained event window; they are not a complete account history.

## Results and observations

Reported sample distribution:

| Logon Type | Count |
|---:|---:|
| 5 | 188 |
| 7 | 6 |
| 11 | 6 |

The counts total 200 and were interpreted as service, unlock, and cached interactive logons respectively. The learner also noted loopback `127.0.0.1` and duplicate-looking records; these were not treated as malicious solely because of their appearance. A sample Type 5 event involving a computer account and `services.exe` was interpreted as a likely normal service logon.

These are user-supplied sample results; event records were not independently reproduced.

## Investigation findings

The provided distribution summarizes logon types in a limited sample. It does not by itself establish suspicious or benign behavior for every event. Validate account identity, host role, source, time, and correlated events before escalation.

## Lessons learned

- XML event data can contain fields that are not obvious in the rendered event summary.
- A group-by count is useful for baselining but can hide unusual individual events.
- Loopback and service activity need host context.
- Event 4688 command-line visibility depends on audit settings.

## Common mistakes and corrections

- **Mistake:** Treating every 4624 as suspicious. **Correction:** Interpret logon type and account context.
- **Mistake:** Calling `127.0.0.1` an external source. **Correction:** Recognize it as loopback.
- **Mistake:** Treating duplicate-looking events as proof of an attack. **Correction:** Correlate record IDs, sessions, and surrounding activity.
- **Mistake:** Assuming event 4688 always contains a full command line. **Correction:** Check audit policy and event fields.

## Assessment

Reported Day 3 assessment: **5/5**.

## Skills gained

Event Viewer navigation, PowerShell event retrieval, XML field extraction, logon-type interpretation, and event-count summarization.
