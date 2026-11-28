# Day 1 — HTTP/HTTPS Fundamentals

## Learning objectives

- Describe the roles of HTTP requests and responses.
- Identify common methods, status codes, headers, and response bodies.
- Explain what HTTPS and TLS provide.
- Use curl to inspect response headers and redirect behavior.

## Core concepts

HTTP is an application-layer protocol using a request/response model. A request includes a method, target, protocol version, headers, and optionally a body. A response includes a status line, headers, and optionally a body. HTTP semantics are defined independently of the underlying transport.

Common methods include `GET` (retrieve a representation), `HEAD` (request headers without the response body), `POST` (submit data for processing), `PUT` (create or replace a target representation), `PATCH` (partially modify), and `DELETE` (request removal). Method behavior and permissions are determined by the application; do not assume an operation is safe simply from its name.

| Status | Meaning |
| --- | --- |
| `200 OK` | The request succeeded; response content depends on the method and application. |
| `301 Moved Permanently` | A redirect indicating a permanent move; clients may follow its `Location`. |
| `304 Not Modified` | A conditional request can use a cached representation; the response normally has no representation body. |

Headers carry metadata and control information; the body carries representation or submitted data when present. HTTPS is HTTP protected by TLS. TLS can provide confidentiality and integrity in transit and authenticate the server when certificate validation succeeds. It does not prove that the server-side application is trustworthy or free of vulnerabilities.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported tools:** `curl`.
- The exact URL, commands, response headers, TLS details, and raw outputs were not provided. Examples below use loopback or documentation-only placeholders and are not captured lab results.

## Practical exercises performed

The learner reported inspecting HTTP responses and redirects with curl, and analyzing `200`, `301`, and `304` responses, including response headers and redirect behavior. No response transcript was supplied, so no particular header value, server, or redirect destination is asserted.

## Commands and code examples

| Example command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `curl -sS -D - -o /dev/null http://127.0.0.1:8000/` | Sends a request and displays response headers while discarding the body. `-sS` suppresses progress but keeps errors; `-D -` writes headers to standard output. | Inspecting a local HTTP service. | Headers and status line if a service responds; connection errors if none is listening. |
| `curl -I -sS https://example.com/` | Sends a `HEAD` request to inspect headers. | A quick header check when the endpoint permits `HEAD`. | Response headers; some servers treat `HEAD` differently from `GET`. |
| `curl -sS -L -D - -o /dev/null http://127.0.0.1:8000/` | Follows redirects and prints response headers for redirect and final responses. | Studying a local redirect chain. | One or more status/header blocks; behavior depends on the endpoint. |

These are suggested command examples, not claims about the exact commands used in the completed exercise. Avoid sending secrets or state-changing data with curl unless the target is authorized and the effects are understood.

## Expected observations

A successful request may return `200`; a redirect commonly includes a `Location` header; a conditional request may receive `304` when the selected representation has not changed. A `304` depends on the request's cache validators and server behavior. No particular response is guaranteed for the example URLs or local port.

## Security implications

Cleartext HTTP does not protect request or response contents from network observers. HTTPS reduces in-transit exposure when TLS is correctly configured and validated, but does not prevent authorization flaws, injection, malicious content, or insecure application logic. Redirects can affect navigation and trust; clients should validate destinations and avoid forwarding sensitive headers to unrelated origins.

## Defensive recommendations

- Serve sensitive web traffic over correctly configured HTTPS and use secure redirects.
- Keep TLS libraries and certificates maintained; validate certificates rather than disabling checks.
- Avoid placing secrets in URLs, which may be recorded in histories, logs, or referrer data.
- Review redirect destinations and ensure authorization is enforced by the application.

## What I learned

The reported exercise connected HTTP status codes and headers with request behavior and redirects. A status code is useful evidence about one response, not a complete assessment of an application's security.

## Limitations and lessons learned

The repository does not contain the original requests, response headers, URLs, or screenshots. The examples are instructional and cannot substitute for the learner's raw lab evidence. `HEAD` is not guaranteed to match a `GET` response in every application.

## Suggested future exercises

In the local server lab, compare a `GET` with `HEAD`, inspect a redirect chain, and make a conditional request using a validator actually observed from that server. Save only sanitized evidence and label it with the environment and time.
