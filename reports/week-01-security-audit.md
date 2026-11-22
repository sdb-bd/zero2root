# Week 1 — Linux Security Audit Report

**Assessment type:** Basic, read-only host-security review in a lab environment

**Evidence status:** User-supplied point-in-time observations; not independently reproduced

**Result:** A limited snapshot for learning purposes—not a certification, penetration test, or assurance that the machine is secure

## Executive summary

The reported review covered a small set of Linux service, socket, firewall, and log checks. The observations included 19 running services, zero failed systemd units, an SSH service unit loaded but inactive (`dead`), no listening sockets displayed by `sudo ss -tulnp` at the time checked, and a NetworkManager-owned UDP DHCP socket. UFW was not installed, and `nft list ruleset` displayed no rules. No journal records matched `_COMM=sshd`; kernel logs showed VirtualBox Drag-and-Drop messages.

These results describe only the commands and moment reported. They do **not** show that the firewall was completely disabled, that all network exposure was absent, or that the machine was fully secure. The review did not establish the full operating-system configuration, external network exposure, every firewall or security control, or service behavior.

## Scope and methodology

### Scope

- A single lab Linux host, described through the supplied observations.
- Checks reported for systemd service state, socket visibility, UFW availability, nftables rules, SSH-related journal matches, and kernel messages.
- The reported Day 7 assessment score.

No host name, distribution/version, assessment date/time, network topology, or complete command transcript was supplied. No other hosts or external network assets are included.

### Methodology

The observations correspond to a basic, primarily read-only inspection:

- Review running and failed systemd units and the SSH service unit state.
- Inspect listening sockets using `sudo ss -tulnp`, including process attribution where available.
- Check whether UFW was installed and inspect the nftables ruleset.
- Search the journal for `_COMM=sshd` and review kernel messages.

The exact command transcript and collection context were not provided for every item. The report therefore records the supplied results as observations rather than claiming a reproducible test procedure.

## Environment limitations

- This was a lab environment, and kernel messages included VirtualBox Drag-and-Drop messages. Virtualization can influence interfaces, sockets, and services.
- Results are point-in-time snapshots; services, sockets, firewall state, and logs can change.
- Tool output depends on privileges, command filters, distribution, versions, and logging configuration.
- No external scan, packet capture, configuration review, authentication test, patch review, or validation from another network vantage point was reported.
- No UFW installation does not identify all firewall controls. An empty displayed nftables ruleset does not rule out enforcement elsewhere or other controls.
- No `_COMM=sshd` journal match does not establish that SSH was never available or that no relevant records exist under another identifier or log source.
- The reported `ss -tulnp` output is limited to the specific command and time; it does not establish the absence of all network activity or possible exposure.

## Audit findings

| ID | Observation (reported) | Interpretation and limitation |
| --- | --- | --- |
| F-01 | 19 running services were observed. | A service count is an inventory snapshot, not a measure of risk by itself. Unit selection and counting method were not supplied. |
| F-02 | 0 failed systemd units were observed. | No failed units appeared in the reported check. This does not evaluate service configuration, vulnerabilities, or units not included by the check. |
| F-03 | The SSH service unit was loaded but inactive (`dead`). | The unit definition was known to systemd but was not active at that time. This does not establish that the package was absent or exclude another SSH implementation or access path. |
| F-04 | `sudo ss -tulnp` displayed no listening sockets during the audit. | No listening socket was displayed by that command at that time. This is not proof that the host had no network exposure, nor does it characterize other vantage points, transient sockets, or controls. |
| F-05 | A UDP DHCP socket, `10.0.2.15:68` to `10.0.2.2:67`, owned by NetworkManager, was observed. | This is consistent with a DHCP client communicating with a DHCP server in the reported lab context. The addresses are reported observations, not generalized configuration or a security verdict. |
| F-06 | UFW was not installed. | Only UFW availability was reported. This does not prove the host lacked firewall policy or other filtering mechanisms. |
| F-07 | `nft list ruleset` displayed no rules. | The queried nftables ruleset showed no rules in the reported command context. This alone does not establish the complete host or network filtering posture. |
| F-08 | No journal entries matched `_COMM=sshd`. | No records matched this filter in the queried journal context. Logging may be absent, rotated, inaccessible, or recorded under other fields or sources. |
| F-09 | Kernel logs showed VirtualBox Drag-and-Drop messages. | The messages indicate VirtualBox-related activity was present in the inspected kernel log. Their security significance cannot be determined from the supplied detail alone. |
| F-10 | Day 7 final assessment score: 10/10. | This is a reported learning assessment result; it is not technical evidence of host security. |

## Risk interpretation

No confirmed exploitable vulnerability is established by the supplied findings. Several observations—such as the missing UFW package, empty displayed nftables ruleset, and no listener rows—are **limited visibility results**, not standalone findings that the host is insecure or secure. The inactive SSH unit may reduce exposure through that particular unit at that moment, but no broader exposure conclusion follows without validating other services, interfaces, routes, and access controls.

The principal concern is **assessment coverage and evidence completeness**: there is insufficient information to determine the host's overall exposure or firewall posture. This is a limitation of the review, not proof of a host vulnerability.

## Recommendations

1. Record the assessment date/time, distribution and version, tool versions, exact commands, privilege context, and relevant redacted output in future reviews.
2. Confirm the system's intended role and required services with its owner; investigate any service that is unnecessary, then disable or remove it only with authorization and change-control awareness.
3. If network exposure matters, validate interfaces, routes, active sockets, and firewall policy using the mechanisms configured for that distribution; corroborate from an authorized external vantage point where appropriate.
4. Determine whether UFW, nftables, another host firewall, hypervisor controls, or upstream network filtering is intended. Document the effective policy rather than relying on one tool's absence or output.
5. Verify SSH requirements and configuration. If SSH is not required, confirm it is not exposed through another unit or implementation; if required, follow the platform's secure configuration and access-management guidance.
6. Review VirtualBox integration features against the lab's needs and trust boundary. Do not infer a vulnerability from the reported Drag-and-Drop log messages alone.
7. Preserve and review relevant logs with time-bounded, appropriately broad queries; account for retention and alternate service identifiers.
8. Re-run the same scoped checks after any approved changes and compare results. Do not publish unredacted host details or logs containing sensitive data.

## Conclusion

The reported checks provide a useful introductory snapshot and identify sensible follow-up questions about service inventory, firewall policy, and evidence coverage. They do not prove that the firewall was completely disabled, and they do not establish that the machine was fully secure. A broader conclusion would require a defined asset scope, reproducible evidence, configuration context, and checks appropriate to the lab's threat model.
