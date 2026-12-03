# Day 5 — Error Handling & Automation

## Learning objectives

- Use `try`, `except`, and `finally` to handle socket errors safely.
- Distinguish timeout, connection refusal, and other operating-system errors.
- Collect results in a list with `append()`.
- Generate timestamped reports using `datetime`, `open()`, `write()`, and append mode.

## Topics covered

Python exception handling, `socket.timeout`, `ConnectionRefusedError`, `OSError`, resource cleanup, timestamp generation, and automated scan reporting.

## Important concepts

`try` contains operations that may fail; `except` handles expected exception classes; `finally` executes cleanup whether the operation succeeds or fails. `ConnectionRefusedError` is a specific `OSError` indicating a refusal. `socket.timeout` indicates the configured waiting period expired; it is not proof that a port is closed. Other `OSError` cases should be recorded or surfaced rather than silently converted into a normal result.

Use `list.append(item)` to add one result object to a list. For files, opening with mode `"a"` appends text to an existing file or creates it if absent; `"w"` replaces existing file content. `datetime.now()` uses the system's local clock and is not necessarily UTC or synchronized.

## Commands and explanations

To run the integrated, loopback-only project from its lab folder:

```bash
python3 network_scanner.py
```

**What:** Performs the configured TCP checks, attempts a local HTTP banner read for port 8000 if open, and appends a report. **Why:** Automate repeated collection and preserve the result. **When:** In the local lab with the intended service running on loopback port 8000. **Expected behavior:** A timestamped entry is appended to `scan_report.txt`; scan states depend on the machine at run time.

## Practical lab

The reported learning covered `try`, `except`, `finally`, `socket.timeout`, `ConnectionRefusedError`, `OSError`, scan automation, and report generation using `datetime.now()`, `open()`, `write()`, and append mode.

The integrated script in [network_scanner.py](labs/network-scanner/network_scanner.py) demonstrates these patterns. It initializes each socket, catches known connection outcomes, closes each created socket in `finally`, and appends result records to a list. It opens the report in append mode and writes a timestamp and result lines.

Example pattern:

```python
results = []
results.append({"port": 8000, "state": "OPEN"})

with open("scan_report.txt", "a", encoding="utf-8") as report:
    report.write("Example report entry\n")
```

This short snippet illustrates list and file append behavior; it is not a recorded scan output.

## Results and observations

The learner reported practicing automated scanning and report generation. Exact report contents, timestamps, and error outputs were not supplied. No generated report is included as evidence.

## Investigation findings

Exception categories should preserve uncertainty: refusal, timeout, and other OS errors have different meanings. Automation improves repeatability but can also repeat mistakes if target scope and output paths are not constrained.

## Lessons learned

- Catch the narrowest expected exception first, then handle other OS errors explicitly.
- Put socket cleanup in `finally` or use a context manager.
- Record outcomes without representing timeouts as closed ports.
- Append mode preserves earlier reports, so repeated runs accumulate data.

## Common mistakes and corrections

- **Mistake:** Catching every exception and suppressing it. **Correction:** Handle expected errors and preserve unexpected failure details.
- **Mistake:** Opening a report with `"w"` when history should be retained. **Correction:** Use `"a"` for append behavior and document accumulation.
- **Mistake:** Assuming local system time is synchronized. **Correction:** Record the clock context and use timezone-aware timestamps where possible.
- **Mistake:** Forgetting to close sockets after exceptions. **Correction:** Use `finally` or a context manager consistently.

## Assessment

No separate Day 5 score was supplied. See [Day 7 — Final Assessment](day-07-final-assessment.md).

## Skills gained

Exception handling, socket resource lifecycle, result collection, timestamped logging, file append operations, and automation safety.
