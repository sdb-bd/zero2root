# Day 3 — Burp Suite Fundamentals

## Learning objectives

- Explain the role of an intercepting proxy in web testing.
- Understand Burp Proxy, HTTP history, forwarding, and Repeater.
- Modify and resend a request in a controlled local environment.
- Recognize proxy trust and certificate considerations.

## Core concepts

Burp Suite can act as an HTTP(S) proxy between a configured client and a server. **Proxy interception** pauses selected requests or responses so a tester can inspect them before forwarding. **HTTP history** records requests and responses observed by the proxy during its session. **Forward** sends a paused message onward. **Repeater** lets a tester edit and resend a captured request for controlled comparison.

Intercepting HTTPS requires the client to trust Burp's local certificate authority for the test session. Installing or trusting a proxy CA changes the client's trust boundary; do this only in a lab profile and remove it when finished. Do not route personal browsing or unrelated credentials through an interception proxy.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported setup:** Burp Proxy listener at `127.0.0.1:8080`.
- **Reported target:** Local Python HTTP server at `127.0.0.1:8000`.
- **Reported features:** Proxy interception, HTTP history, forwarding, Repeater, and request-header modification.
- Exact browser configuration, Burp version, server command, request headers, and raw responses were not supplied.

## Practical exercises performed

The learner reported intercepting requests to the local Python server, reviewing HTTP history, forwarding traffic, and using Repeater to modify request headers. The reported comparison observed HTTP `304` and then `200` after request headers were modified. Exact header names and values are not available, so this guide does not claim which validator or other header caused the change.

## Commands and code examples

The following command is a **representative example**, not a confirmed transcript:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

**What:** Starts Python's basic static-file HTTP server on loopback port 8000. **Why:** Provides a local endpoint for simple proxy practice. **When:** In a disposable lab directory, with no sensitive files present. **Expected behavior:** The server reports requests in its terminal; clients on the same host can connect through loopback. Python's basic server is not intended for production.

The reported Burp listener address was `127.0.0.1:8080`. To inspect the local endpoint without Burp, this illustrative curl command can be used:

```sh
curl -sS -D - -o /dev/null http://127.0.0.1:8000/
```

Burp interface labels and workflows can vary by version. The command above does not reproduce the reported Repeater exercise.

## Expected observations

HTTP history should contain requests that the configured browser or client sent through the proxy. Forwarding should allow a paused request to continue to the local server. A changed request header can change server or cache behavior, but the result depends on the exact application and headers. The reported `304`/`200` comparison is recorded as observed; no response body or specific causal header is asserted.

## Security implications

An intercepting proxy can expose credentials, cookies, and request bodies. A trusted proxy CA can enable inspection of HTTPS traffic from a configured client. Repeater can replay state-changing requests, so even local testing should use disposable data and understand request effects.

## Defensive recommendations

- Keep proxy listeners bound to loopback for local-only exercises; verify listener scope before use.
- Use a dedicated test browser/profile and synthetic accounts and data.
- Do not install a proxy CA into a general-purpose or production trust store.
- Remove temporary certificates and proxy settings when the exercise ends.
- Use access controls and TLS appropriately in real applications; proxy inspection is not itself a security control.

## What I learned

The reported exercise showed how an HTTP proxy can expose and replay requests, and how changing headers can alter a response. The lab was scoped to loopback addresses.

## Limitations and lessons learned

No request/response capture, exact modified header, server command transcript, or Burp version was supplied. The `304` and `200` observations do not establish that one header universally causes a particular status.

## Suggested future exercises

Repeat the comparison with a documented, harmless local resource and identify the exact cache validator used. Save a sanitized pair of requests and responses, excluding cookies and other identifiers.
