# Week 4 — Python for Cybersecurity Learning Report

**Learning area:** Python programming and local network tooling

**Reported Python version:** 3.14.8

**Final assessment:** 28.5/30 (95%)

**Scope:** Educational exercises and loopback-only network practice

## Executive summary

Week 4 progressed from Python fundamentals to local TCP communication, a small TCP connect scanner, HTTP banner inspection, error handling, automated reporting, and an integrated scanner project. The reported network exercises used `127.0.0.1`, including a TCP client/server on port `5000` and an HTTP test service on port `8000`.

The reported Day 4 banner was `SimpleHTTP/0.6 Python/3.14.8`. The specific per-port outcomes from Day 3, exact client/server message output, Day 6 scan transcript, and generated report contents were not supplied. This report does not reconstruct or invent them.

## Scope and environment

- Python version: **3.14.8**, as reported.
- Networking scope: local loopback address `127.0.0.1`.
- Reported ports: `5000` for the TCP client/server, `8000` for the HTTP test service, and `22`, `80`, `443`, `8000`, and `5000` for the TCP scanner exercise.
- The code in the repository is a representative, standard-library implementation of the described exercises. It is not claimed to be a byte-for-byte copy of the original lab source.
- No remote targets or production systems are in scope.

## Methodology

This documentation is based on the learner's supplied activity summary. It separates reported exercises and observations from runnable examples added for clarity. No packet captures, scan logs, screenshots, or per-port results were supplied.

The lab scripts intentionally configure `127.0.0.1` and a small fixed port list. Any scan outside a system the user owns or has explicit written authorization to test is out of scope.

## Activities and learning outcomes

| Day | Activity | Reported outcome |
|---|---|---|
| 1 | Python types, variables, conditions, functions, indentation, loops, counters, and failed-attempt risk classification | Python 3.14.8 was used; no original code or detailed output was supplied. |
| 2 | TCP client and server using IPv4 stream sockets | Successful client/server communication on `127.0.0.1:5000` was reported. |
| 3 | Multi-port TCP connect scanner using `connect_ex()`, timeout, and socket closure | Tested `22`, `80`, `443`, `8000`, and `5000` on loopback; individual states were not supplied. |
| 4 | HTTP `HEAD` request and server-header inspection | `SimpleHTTP/0.6 Python/3.14.8` was reported on local port `8000`. |
| 5 | Exception handling and scan report automation | Practiced timeout/refusal/OS-error handling, `finally`, datetime, file writing, and append mode. |
| 6 | Integrated TCP scanner, local HTTP detection, and report generation | Project components were reported; exact run output/report was not supplied. |
| 7 | Final assessment | **28.5/30 (95%)**. |

## Project summary

The integrated [network scanner](../labs/network-scanner/network_scanner.py) demonstrates:

- An explicit loopback target and a fixed port list.
- TCP connection attempts with a timeout.
- Separate `OPEN`, `CLOSED`, `TIMEOUT`, and `ERROR` outcomes.
- Socket closure in `finally`.
- HTTP `HEAD` banner inspection only for `127.0.0.1:8000` when the TCP check is open.
- Result storage in a list using `append()`.
- A local-time timestamp and append-mode report generation.

The program is deliberately limited. It does not perform UDP scanning, stealth scanning, vulnerability detection, or operating-system fingerprinting.

## Assessment results

The reported final result was **28.5/30 (95%)**. No question-level prompts or answer results were provided, so this report does not infer them.

## Skills gained

- Python control flow, functions, loops, and basic data types
- TCP client/server programming with IPv4 sockets
- TCP connect scanning and cautious interpretation of connection outcomes
- HTTP `HEAD` requests and banner inspection
- Exception handling, `finally` cleanup, and report file handling
- Small-project decomposition and communicating scope limitations

## Limitations

- The original lab source files, exact outputs, timestamps, and screenshots were not supplied.
- Individual scan results for ports `22`, `80`, `443`, `8000`, and `5000` were not supplied.
- The Day 4 banner is learner-reported; no raw HTTP response was supplied for independent verification.
- A TCP timeout is ambiguous and a refusal is only a point-in-time observation from the local host.
- Server banners are self-reported and are not proof of software provenance, version, or vulnerability.
- The scanner is a learning tool for a small loopback configuration, not a production or large-network scanner.
- `datetime.now()` uses the host clock; clock synchronization and timezone configuration were not supplied.

## Recommendations and future improvements

1. Retain sanitized source code and exact local run commands with future exercises; never store credentials or sensitive output.
2. Add unit tests using mocked sockets for success, refusal, timeout, generic OS errors, and guaranteed closure.
3. Record scan timestamp, configured target/ports, timeout, and tool version with results.
4. Consider structured JSON reports and explicit time-zone handling for easier comparison.
5. Keep any future target support allowlisted and authorized; do not silently expand scan scope.
6. Treat banners and connection states as evidence inputs, not security conclusions.

## Conclusion

Week 4 provided hands-on practice with Python fundamentals and carefully scoped local TCP tooling. The reported successful local communication, HTTP banner observation, and final assessment are documented without inventing unprovided output. The included scripts make the described concepts reviewable while preserving loopback-only scope and stating the limits of basic scanning.
