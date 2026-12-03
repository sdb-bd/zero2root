# Day 6 — Python Network Scanner Project

## Learning objectives

- Explain the components and workflow of a small TCP scanner.
- Combine port checks with local HTTP service detection.
- Collect structured results and write an append-only report.
- State the project's scope and limitations accurately.

## Topics covered

Python sockets, TCP connect checks, HTTP banner detection, loopback scoping, error handling, result lists, timestamps, and file reporting.

## Important concepts

The project is a small sequential scanner designed for a local exercise. It has four conceptual stages:

1. **Configuration:** fixed target `127.0.0.1`, explicit ports `22`, `80`, `443`, `8000`, and `5000`, and connection timeouts.
2. **TCP checks:** attempt one connection per target/port and distinguish open, refused/closed, timeout, and other OS errors.
3. **Local HTTP detection:** only if `127.0.0.1:8000` accepts TCP, issue a bounded `HEAD` request and look for a `Server:` response header.
4. **Reporting:** append each structured result to a list and write a timestamped summary to `scan_report.txt`.

Sockets are closed in `finally` blocks, including when connection attempts or banner reads fail. The output is a point-in-time observation from loopback.

## Commands and explanations

Start the optional test web server from a clean, disposable directory:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then in another terminal, run from `labs/network-scanner/`:

```bash
python3 network_scanner.py
```

**What:** Starts a local HTTP service, then performs configured local TCP checks and writes a report. **Why:** Demonstrate TCP scanning, one local HTTP header lookup, and automation together. **When:** In the lab only. **Expected behavior:** A result for each configured port; if port 8000 is open, the script attempts to read its HTTP server header. Actual states vary and were not supplied for the completed exercise.

The script contains no target command-line argument and is configured only for loopback. Do not broaden its target list or port set without authorization and explicit scope.

## Practical lab

The learner reported building an integrated Python Network Scanner that performs TCP port scanning, HTTP service detection, and report generation. The representative implementation is [network_scanner.py](labs/network-scanner/network_scanner.py).

Its architecture reuses small functions:

- `scan_port()` handles one configured TCP connection and returns a result dictionary.
- `grab_local_http_banner()` is called only for the local test service on port `8000`.
- `write_report()` uses timezone-aware local `datetime.now()`, opens the report in append mode, and writes each result.
- `main()` iterates only over the fixed targets and ports, appends each result to a list, prints a concise summary, and writes the report.

This checked-in example documents the described project; the original project source was not supplied. It does not claim that every line reproduces the learner's implementation.

## Results and observations

The reported project included TCP checks, HTTP service detection, and scan-report generation. The known banner observed during the separate Day 4 exercise was `SimpleHTTP/0.6 Python/3.14.8` on local port 8000. No Day 6 scan transcript, per-port states, report contents, or run timestamp was provided; none is fabricated here.

## Investigation findings

The project demonstrates basic network automation in an explicitly local scope. An open TCP connection indicates reachability from the local process at that moment; a banner is self-reported and does not verify software provenance or vulnerability status.

## Lessons learned

- Keep target scope explicit and narrow by default.
- A timeout and a refusal convey different evidence.
- Close every socket reliably, including on exceptions.
- Save results in a format that preserves the time and scan context.
- Avoid turning a small learning utility into an unbounded scanner.

## Common mistakes and corrections

- **Mistake:** Assuming a port is closed because a connection timed out. **Correction:** Preserve a separate timeout state.
- **Mistake:** Treating an HTTP banner as verified software inventory. **Correction:** Record it as a self-reported response header.
- **Mistake:** Scanning beyond the configured scope. **Correction:** Keep targets explicit and obtain authorization before any scope change.
- **Mistake:** Overwriting prior reports unintentionally. **Correction:** Use append mode when history is intended and label each run with a timestamp.

## Limitations and future improvements

- Sequential checks and a small fixed port list do not scale to large networks.
- Timeouts can be caused by filtering or transient conditions and are inconclusive.
- The scanner is TCP-only and does not probe UDP.
- HTTP header inspection is limited to loopback port 8000 and a bounded response size.
- Banners can be inaccurate; no vulnerability detection or OS fingerprinting is implemented.
- `datetime.now()` depends on the system clock; the local time zone is recorded but clock synchronization is not verified.
- Future work could add unit tests using mocked sockets, structured JSON reporting, elapsed-time tracking, and carefully controlled target allowlisting.

## Assessment

No separate Day 6 score was supplied. See [Day 7 — Final Assessment](day-07-final-assessment.md).

## Skills gained

Small-project decomposition, TCP scanner logic, HTTP header detection, socket lifecycle management, exception classification, list-based result collection, and file-based reporting.
