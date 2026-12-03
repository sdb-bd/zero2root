# Day 7 — Final Assessment

## Learning objectives

- Review the Python and network-programming skills covered during Week 4.
- Explain the limits of local TCP scanning and HTTP banner inspection.
- Record the final assessment result without inventing question-level evidence.

## Topics covered

The reported assessment covered Python fundamentals, socket programming, TCP port scanning, HTTP banner grabbing, error handling, automation/reporting, and the integrated scanner project. No individual questions or answer breakdown were supplied.

## Important concepts

The week combined core Python syntax with standard-library networking. A scanner result is an observation: open means a connection succeeded, closed means an explicit refusal was observed, and timeout means the result is inconclusive within the wait interval. A service banner is self-reported metadata, not proof of vulnerability or exact software state.

## Commands and explanations

No assessment command transcript was supplied. The key lab entry points are linked below; run them only in the local lab environment described in each guide.

| Command | What / Why | When | Expected behavior |
|---|---|---|---|
| `python3 client.py` | Runs the loopback TCP client. | With the local server already listening. | Sends a sample message and prints the server response. |
| `python3 tcp_port_scanner.py` | Runs fixed loopback TCP checks. | Local scanning exercise. | Prints current results for the configured ports. |
| `python3 http_banner.py` | Requests an HTTP response header from local port 8000. | While the local HTTP server is listening. | Prints a `Server:` header if supplied. |
| `python3 network_scanner.py` | Runs the integrated loopback scanner and appends a report. | Local project exercise. | Prints scan states and report path; actual port results vary. |

## Practical lab

The final assessment followed the week's Python and networking exercises. Practical skills included building a local TCP client/server, scanning a fixed local port list, reading an HTTP banner from the local service, handling expected socket exceptions, closing sockets, and generating reports.

No new assessment code or unreported test result is introduced in this guide.

## Results and observations

**Reported final assessment score: 28.5/30 (95%).**

No question-level scores, exact assessment prompts, or additional output were supplied.

## Investigation findings

The final assessment demonstrates reported learning across the Week 4 curriculum. It does not certify general network-scanning expertise or establish that a real target was assessed.

## Lessons learned

- Use Python's standard library to build small, understandable local tools.
- Control scanner scope through configuration and avoid arbitrary targets.
- Preserve uncertainty in socket results and verify what a banner can actually prove.
- A complete exercise includes cleanup, error paths, and transparent reporting.

## Common mistakes and corrections

- **Mistake:** Assuming the assessment score validates every implementation detail. **Correction:** Treat it as a reported learning result, separate from code review.
- **Mistake:** Reporting missing port responses as closed. **Correction:** Use a distinct timeout/inconclusive state.
- **Mistake:** Assuming scanner results generalize beyond loopback. **Correction:** State the target, port list, time, and vantage point.
- **Mistake:** Treating a version banner as vulnerability evidence. **Correction:** Verify with authorized inventory and patch data.

## Assessment

Final assessment: **28.5/30 (95%)**.

## Skills gained

Python fundamentals, TCP socket programming, local port checks, HTTP header inspection, exception handling, socket cleanup, result aggregation, report writing, and communicating technical limitations.
