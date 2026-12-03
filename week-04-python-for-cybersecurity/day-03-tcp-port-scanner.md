# Day 3 — TCP Port Scanner

## Learning objectives

- Use Python sockets for TCP connection checks.
- Explain `connect_ex()`, `settimeout()`, and socket cleanup.
- Distinguish open, closed, and timed-out connection attempts.
- Keep scanning explicitly scoped to an authorized local target.

## Topics covered

Multi-port TCP connect scanning, `socket.connect_ex()`, connection timeouts, errno values, and `socket.close()`.

## Important concepts

A **TCP connect scan** attempts a connection using the operating system's socket API. With `connect_ex()`, a return value of zero indicates a successful connection; a nonzero error code indicates a connection error. A refused connection is evidence that the attempt received an active refusal at that time, usually because no listener accepted it. A timeout means no conclusive response arrived within the configured interval; filtering, packet loss, or other network conditions can contribute. A timeout must not be reported as definitively closed.

An **open** result means a TCP connection was established from the scanner's vantage point at that moment. It does not establish that the service is safe, reachable from other networks, or vulnerable.

## Commands and explanations

From `labs/port-scanner/`, run:

```bash
python3 tcp_port_scanner.py
```

**What:** Runs the scanner against the fixed loopback address and configured ports. **Why:** Practice TCP connect behavior and result handling. **When:** Only in the local lab or an explicitly authorized scope. **Expected behavior:** One result per configured port, with state depending on the local host at run time. The exact port-state results were not provided and are not invented here.

The provided script uses the ports reported as tested: `22`, `80`, `443`, `8000`, and `5000`, all on `127.0.0.1`. It does not accept a user-supplied target.

## Practical lab

The learner reported creating a multi-port TCP scanner using `connect_ex()`, `settimeout()`, and `socket.close()`, and testing the five listed ports on loopback. The runnable example is [tcp_port_scanner.py](labs/port-scanner/tcp_port_scanner.py).

**What:** Attempt bounded TCP connections to a small fixed list of local ports. **Why:** Learn how client socket connection outcomes appear to a script. **When:** In a controlled local environment. **Expected behavior:** Results vary based on local listeners, firewall behavior, and timeout. This documentation does not claim which ports were open, closed, or timed out in the original exercise.

## Results and observations

The tested target and port list are reported above. No per-port results, exact timeout, or raw output were supplied. The scanner uses `OPEN`, `CLOSED`, `TIMEOUT`, and `ERROR` labels; `ERROR` preserves cases that should not be forced into the other categories.

## Investigation findings

This is a small TCP reachability exercise, not a vulnerability assessment. It does not perform UDP scanning, stealth scanning, service vulnerability detection, or operating-system fingerprinting.

## Lessons learned

- `connect_ex()` returns an error code rather than raising for ordinary connection failures; timeout can still raise `socket.timeout`.
- A refusal and a timeout are different observations.
- Every socket should be closed even when a connection attempt fails.
- Results are local to the scanner's network vantage point and time.

## Common mistakes and corrections

- **Mistake:** Marking every nonzero `connect_ex()` result as closed. **Correction:** Only classify an explicit refusal as closed; preserve other errors.
- **Mistake:** Treating timeout as closed. **Correction:** Label it `TIMEOUT` or indeterminate.
- **Mistake:** Scanning an arbitrary address without authorization. **Correction:** Keep the example fixed to loopback and obtain permission for any other scope.
- **Mistake:** Leaving sockets open. **Correction:** Close them in `finally`.

## Assessment

No separate Day 3 score was supplied. See [Day 7 — Final Assessment](day-07-final-assessment.md).

## Skills gained

TCP connect checks, errno-aware result handling, timeout configuration, explicit target scoping, and socket cleanup.
