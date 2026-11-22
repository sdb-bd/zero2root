# Day 7 — Linux Security and Hardening

## Learning objectives

- Inspect systemd units and distinguish loaded, active, and enabled states.
- Review listening sockets, firewall state, and system logs without overclaiming.
- Follow a repeatable, evidence-led basic host-audit method.
- State findings, uncertainty, limitations, and recommendations clearly.

## Concepts

### systemd services and sockets

`systemd` is a common Linux init and service manager. A unit can be **loaded** (its definition is known), **active** (its current runtime state is active, with substate details), and **enabled** (configured to start through an enablement relationship). These are separate properties. `inactive (dead)` means the unit is not currently active; it does not by itself prove the software is absent or that no alternative service is running.

Socket units can activate services on demand. A service inventory and a socket inventory answer different questions. A listening socket is an observation at a point in time; exposure depends on bind address, routing, firewall policy, network location, and application behavior.

### Firewall and logs

Firewalls filter traffic using rules at particular points in the network stack. UFW is a management frontend; nftables is a kernel packet-filtering framework and ruleset interface. A missing UFW installation does not establish firewall policy. An empty `nft list ruleset` output is limited to the rules visible through that command and context; other enforcement points or controls may exist.

`journalctl` queries systemd journal records. `dmesg` reads kernel ring-buffer messages, subject to permissions and retention. No matching log entry means no match was returned for that query—not necessarily that an event never occurred.

## Commands

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `systemctl list-units --type=service --state=running` | Lists currently running service units. | Getting a runtime service snapshot. | Service rows; count depends on filters and system state. |
| `systemctl list-units --type=service --all` | Lists loaded service units, including inactive units. | Comparing unit states. | Unit names and active/substate descriptions for loaded units. |
| `systemctl list-unit-files --type=service` | Lists installed unit-file availability and enablement state. | Checking whether units are configured to start. | Unit file rows and states such as `enabled`, `disabled`, or `static`. |
| `systemctl status <unit>` | Shows status and recent messages for a named unit. | Investigating a known service. | Loaded/active state and recent log context; access may be restricted. |
| `ss -tulnp` | Shows TCP/UDP listening sockets, numeric addresses, and processes where permitted. | Checking listeners without resolving names. | Rows for visible listeners; elevated privileges improve process attribution. |
| `ss -tunap` | Shows TCP/UDP sockets, numeric endpoints, and processes where permitted. | Reviewing listeners and non-listening sockets. | Socket rows and states; output is a point-in-time view. |
| `sudo ufw status verbose` | Queries UFW status if installed. | On systems using UFW. | Status and rules, or a command-not-found error if absent. |
| `sudo nft list ruleset` | Displays the nftables ruleset visible to the caller. | Inspecting nftables policy with appropriate privileges. | Rules or no displayed rules; absence of displayed rules is not proof of no filtering elsewhere. |
| `journalctl -p warning..alert --since today` | Queries higher-priority journal entries in a time window. | Reviewing recent warnings and alerts. | Matching entries or no entries for the specified query. |
| `journalctl _COMM=sshd` | Filters journal records by the `sshd` command field. | Looking for records matching that field. | Matching records or no matches; logs may use other identifiers or be unavailable. |
| `dmesg --ctime` | Displays kernel-ring-buffer messages with human-readable times on supported versions. | Reviewing recent kernel messages. | Kernel messages, subject to permissions, buffer retention, and implementation. |

`<unit>` is a placeholder for a unit name, such as `ssh.service` on some distributions. Service names vary. Use administrative privileges only when authorized; never change firewall or service state just to make an audit command produce output.

## Practical exercises

1. Compare running services with installed unit files; note how loaded, active, and enabled differ.
2. Inspect listening sockets with `ss -tulnp`; record the time and whether process attribution was available.
3. Check UFW only if installed, and inspect nftables separately. Do not equate one tool's result with the host's complete policy.
4. For a failed unit, use `systemctl status <unit>` and relevant `journalctl` filters. Preserve exact errors and timestamps.
5. Review a small, authorized log window with `journalctl` and `dmesg`; distinguish relevant observations from unrelated platform messages.

## Basic audit methodology

1. **Define scope:** identify the host, authorization, time window, and checks performed.
2. **Collect state:** capture service, socket, firewall, and relevant log observations using read-only commands where possible.
3. **Validate context:** confirm command permissions, filters, tool availability, and platform-specific names.
4. **Record evidence:** preserve exact output or a redacted excerpt with collection time; separate facts from interpretation.
5. **Assess risk proportionately:** describe plausible impact and uncertainty without turning absence of evidence into proof of safety.
6. **Recommend and recheck:** propose least-disruptive actions, get owner approval before changes, and verify afterward.

## Reported lab observations

The following are user-supplied point-in-time observations, not independently reproduced findings:

- **19 running services** were observed.
- **0 failed systemd units** were observed.
- The SSH service unit was **loaded but inactive (`dead`)**.
- `sudo ss -tulnp` displayed **no listening sockets** during the audit.
- A UDP DHCP socket from `10.0.2.15:68` to `10.0.2.2:67`, owned by NetworkManager, was observed.
- **UFW was not installed.**
- `nft list ruleset` displayed **no rules**.
- No journal entries matched `_COMM=sshd`.
- Kernel logs showed **VirtualBox Drag-and-Drop messages**.
- The Day 7 final assessment score was **10/10**.

The separate SSH-related observations are not inherently contradictory: the reported inactive SSH unit and no `_COMM=sshd` matches indicate no active/matching evidence in those checks, while the UDP DHCP observation concerns a different service. The listener observation is stated exactly as supplied; its output should not be reinterpreted as a complete picture of all network traffic or controls.

## Key takeaways

- Runtime state, boot enablement, and unit-file presence are distinct.
- Empty or absent output is bounded by the tool, privilege, time, and filter used.
- Firewall findings must be scoped to the inspected mechanism and environment.

## Common mistakes

- Calling a service "disabled" because it is inactive, or "running" because it is enabled.
- Equating no listed listeners with no possible network exposure.
- Declaring a firewall completely disabled because UFW is absent or one ruleset is empty.
- Treating no matching log records as proof that an event never happened.
- Making configuration changes during an evidence-collection pass without documenting them.

## Knowledge check

1. What is the difference between `active` and `enabled`?
2. Why is `ss -tulnp` a point-in-time observation rather than a complete exposure assessment?
3. What can and cannot be concluded from no `_COMM=sshd` matches?
4. Why does missing UFW not establish that no firewall controls exist?

## Related report

See the [Week 1 security audit report](../../reports/week-01-security-audit.md) for scope, risk interpretation, limitations, and recommendations based on the reported observations.
