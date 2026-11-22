# Day 3 — Nmap Basics

## Learning objectives

- Explain Nmap's role in network discovery and service assessment.
- Recognize common host-discovery, TCP, UDP, and version-detection options.
- Scope scans to an authorized lab and interpret ambiguous results carefully.

## Concepts

**Nmap** is a network exploration and security auditing tool. Depending on privileges, target behavior, network controls, and options, it can perform host discovery, port scanning, service/version detection, and other tasks. It reports observations from a particular vantage point; it does not prove that a service is safe or that a host is absent.

- **Host discovery** uses probes to determine which targets appear reachable. Firewalls can block probes.
- **TCP SYN scan (`-sS`)** sends SYN probes and infers port state from responses without completing a normal TCP connection in typical cases. It commonly requires elevated privileges.
- **TCP connect scan (`-sT`)** asks the operating system to complete TCP connections; useful when raw-packet privileges are unavailable.
- **UDP scan (`-sU`)** probes UDP ports. Results can be slow or ambiguous because many UDP services do not respond; `open|filtered` does not distinguish an open port from filtering.
- **Service/version detection (`-sV`)** sends additional probes to identify likely services and versions. Banners and guesses can be inaccurate.
- **Port selection (`-p`)** limits the scan to specified ports or ranges.
- **`-Pn`** skips host discovery and treats targets as online for scanning; it does not bypass firewalls or access controls.

## Commands

Run only against your own machine or an explicitly authorized lab. These examples target loopback (`127.0.0.1`) and are **command examples**, not evidence that a scan was run or any result was observed.

| Example | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `nmap -sn 127.0.0.1` | Host discovery without a port scan. | Learning discovery behavior on a permitted target. | A short host-discovery report; local and privilege-dependent behavior varies. |
| `sudo nmap -sS -p 22,80 127.0.0.1` | SYN scan of two selected TCP ports. | In a lab when authorized and raw-scan privileges are available. | Port states such as `open`, `closed`, or `filtered`, depending on the host. |
| `nmap -sT -p 22,80 127.0.0.1` | TCP connect scan of the same selected ports. | When a connect scan is appropriate or raw privileges are unavailable. | Connection-based port-state results; target logs may record connections. |
| `sudo nmap -sU -p 53,123 127.0.0.1` | UDP scan of selected ports. | In a controlled lab; UDP probes may take longer. | States may include `open`, `closed`, `open|filtered`, or `filtered`. |
| `nmap -sV -p 22,80 127.0.0.1` | Attempts service/version identification on selected ports. | After confirming scan authorization and scope. | Service guesses or no identification; results are not definitive. |
| `nmap -Pn -p 80 127.0.0.1` | Skips discovery and scans the selected port as if the host were up. | When discovery probes are blocked but the target is authorized. | A port result if the target is reachable; this does not evade filtering. |

### Illustrative output (not a lab result)

```text
PORT   STATE  SERVICE
22/tcp closed ssh
80/tcp open   http
```

This fabricated example only illustrates the format. It is not a result from this repository's lab. `open` means a probe found a listener responding as expected at that time; `closed` and `filtered` have different meanings and are not security verdicts.

## Practical exercises

1. Read `nmap --help` or the installed manual to verify options supported by your version.
2. In an isolated, authorized lab, compare a small `-sS` scan with `-sT`.
3. Scan only explicitly selected ports, then compare with a version-detection run.
4. Record target scope, date/time, command, tool version, vantage point, and output. Redact sensitive details before publishing.

Do not scan public IP ranges, campus or workplace networks, or other people's devices without explicit authorization. A lab or training platform's rules may impose narrower restrictions.

## Key takeaways

- Scan results are time- and vantage-point-dependent observations.
- Discovery failure does not prove a host is down; `-Pn` changes discovery behavior, not authorization.
- UDP and version-detection results require cautious interpretation.

## Common mistakes

- Treating `filtered` or no response as proof that a port is closed.
- Treating a detected version string as verified software inventory.
- Scanning a target merely because it is reachable.
- Publishing raw scan output that exposes sensitive infrastructure.

## Knowledge check

1. How does `-sT` differ from `-sS`?
2. Why can a UDP result be ambiguous?
3. What does `-Pn` change, and what does it not change?
