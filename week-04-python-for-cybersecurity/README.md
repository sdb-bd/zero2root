# Week 4 — Python for Cybersecurity

Week 4 documents reported Python practice progressing from language fundamentals to local TCP communication, a multi-port TCP scanner, HTTP banner inspection, error handling, and an integrated network-scanning exercise. Network examples in this portfolio are limited to explicitly configured loopback targets; this work is a learning exercise, not a penetration test.

## Learning objectives

- Use Python variables, basic types, conditions, functions, loops, and indentation.
- Explain TCP socket setup and client/server communication.
- Interpret TCP connection outcomes without treating a timeout as a definitive port state.
- Read a local HTTP server banner and handle common socket errors.
- Combine scanning and reporting into a small, constrained Python project.

## Day-by-day summary

| Day | Topic | Reported practical work |
|---|---|---|
| 1 | Python fundamentals | Practiced Python 3.14.8, types, conditions, functions, loops, and a failed-attempt risk classification example. |
| 2 | Python socket programming | Built and tested a TCP server/client on `127.0.0.1:5000`; successful local communication was reported. |
| 3 | TCP port scanner | Created a multi-port scanner and tested `22`, `80`, `443`, `8000`, and `5000` on `127.0.0.1`. Individual port states were not supplied. |
| 4 | Banner grabbing and service detection | Used an HTTP `HEAD` request and detected `SimpleHTTP/0.6 Python/3.14.8` on local port `8000`. |
| 5 | Error handling and automation | Studied `try`, `except`, `finally`, socket exceptions, timestamps, and report writing/appending. |
| 6 | Python network scanner project | Built an integrated scanner for TCP checks, local HTTP service detection, and scan-report generation. |
| 7 | Final assessment | **28.5/30 (95%)** reported. |

The precise output from the Day 2 client/server exchange and the per-port Day 3 states were not supplied, so they are not reconstructed here.

## Tools and technologies

- Python **3.14.8** (reported learning environment)
- Python `socket`, `datetime`, `errno`, `pathlib`, and file I/O
- TCP over IPv4 (`AF_INET`, `SOCK_STREAM`)
- Local test endpoint: `127.0.0.1`; server ports `5000` and `8000`

The checked-in code is written using standard-library APIs and avoids dependencies. No claim is made that Python 3.14.8 is installed in every environment where this repository is viewed.

## Practical labs

- [TCP client/server](labs/tcp-client-server/)
- [TCP port scanner](labs/port-scanner/)
- [HTTP banner grabbing](labs/banner-grabbing/)
- [Integrated network scanner](labs/network-scanner/)

All scanner scripts have loopback targets and a small explicit port list. Do not change their scope to scan systems without authorization.

## Final project

The [integrated network scanner](labs/network-scanner/network_scanner.py) checks configured TCP ports on `127.0.0.1`, uses a connection timeout, classifies connection outcomes, and closes sockets in `finally` blocks. Only when the local HTTP service on port `8000` is open does it send a bounded HTTP `HEAD` request and inspect the server header. Results are collected in a list and appended to a timestamped text report.

The scanner does **not** perform UDP scanning, stealth scanning, vulnerability detection, or operating-system fingerprinting.

## Assessment

Reported Day 7 final assessment: **28.5/30 (95%)**. Assessment topics included Python fundamentals, sockets, TCP scanning, HTTP banner inspection, error handling, automation, and the integrated scanner. No assessment questions or per-question results were supplied.

## Skills gained

- Python control flow, functions, loops, collections, and file handling
- TCP socket client/server communication on loopback
- Bounded TCP connect checks and careful result interpretation
- HTTP `HEAD` request construction and server-header inspection
- Exception handling and guaranteed socket cleanup
- Timestamped report generation and append-mode output

## Limitations and future improvements

- A TCP connect scan only reports behavior from this host at the time of the check; filtering and timeouts can make the result ambiguous.
- Banner strings are self-reported by services and can be absent, changed, or misleading.
- The lab uses a small fixed loopback target/port configuration and is not designed for large networks.
- The report uses the local system clock; clock correctness and time zone affect interpretation.
- Future improvements could add structured JSON output, input validation for a controlled lab target allowlist, tests with mocked sockets, and clearer elapsed-time/scan metadata. Any broader target support must remain authorization- and scope-controlled.

See the [Week 4 learning report](reports/week-04-learning-report.md) for a consolidated record and evidence limitations.
