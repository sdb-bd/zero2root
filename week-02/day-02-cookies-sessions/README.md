# Day 2 — Cookies and Sessions

## Learning objectives

- Distinguish browser cookies from server-side session state.
- Explain `Set-Cookie` and `Cookie` headers and important cookie attributes.
- Understand why session identifiers require careful handling.
- Identify mitigations for session theft and misuse.

## Core concepts

A **cookie** is a small value a user agent stores and sends under matching scope and policy. A server commonly sends one using `Set-Cookie`; the browser later returns eligible values in a `Cookie` request header. A **session** is application state associated with a client across requests, commonly referenced by an opaque session identifier in a cookie. The cookie is not the session itself.

Important cookie attributes:

- `Secure`: send the cookie only over secure transport (normally HTTPS).
- `HttpOnly`: prevent access through ordinary browser script APIs; it does not stop the browser from sending the cookie with requests.
- `SameSite=Strict`, `Lax`, or `None`: influence cross-site cookie sending. `None` generally requires `Secure`; exact behavior depends on user-agent policy.
- `Domain`, `Path`, and expiry attributes: scope or control cookie lifetime; narrower scope is generally preferable when practical.

An authenticated session identifier is a bearer credential: anyone who obtains a valid identifier may be able to act as that session until it expires or is revoked. Session hijacking describes unauthorized use of another user's session. It can result from theft, insecure transport, script-accessible storage, weak session lifecycle, or other compromise; the term does not describe one particular attack method.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported activity:** Created sample cookie and session notes.
- No notes, cookie values, browser captures, or actual headers were supplied. No real session identifier is reproduced here.

## Practical exercises performed

The learner reported creating sample notes about cookies and sessions, their headers and attributes, session identifiers, and session security. No exact exercise steps or captured `Set-Cookie` values are available.

## Commands and code examples

The following is a **fictional header example**, not captured output. It contains a placeholder value rather than a usable credential:

```http
Set-Cookie: session=REDACTED_EXAMPLE; Path=/; Secure; HttpOnly; SameSite=Lax
```

An eligible later request might contain:

```http
Cookie: session=REDACTED_EXAMPLE
```

Browsers do not send cookie attributes such as `HttpOnly` back in the `Cookie` request header; those are server-set policies.

| Example | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `curl -sS -D - -o /dev/null http://127.0.0.1:8000/` | Displays response headers from a local service, where a `Set-Cookie` header might appear. | Inspecting an authorized local exercise. | Header output if returned; it does not create a browser cookie jar. |
| `curl -sS -b 'session=REDACTED_EXAMPLE' http://127.0.0.1:8000/` | Sends an illustrative cookie to a local endpoint. | Only when demonstrating cookie transmission against a controlled local service. | The server may receive the value; this is a placeholder, not a real token. |

These are examples, not commands reported as run. Do not put real cookies or session identifiers in shell history, screenshots, public repositories, or URLs.

## Expected observations

A browser or HTTP client may send a cookie only when its domain, path, expiry, transport, and same-site rules allow it. `HttpOnly` affects script access, not network transmission. A server may rotate or invalidate session identifiers at login, privilege changes, or logout.

## Security implications

Session identifiers can grant account access. Missing `Secure` may expose them over cleartext HTTP; missing `HttpOnly` can increase exposure to script-based theft; overly broad scope or weak lifecycle can make unintended disclosure or replay more likely. `SameSite` is a useful cross-site request defense but is not a replacement for CSRF defenses or authorization checks.

## Defensive recommendations

- Use unpredictable, server-generated session identifiers and store only what is needed.
- Set `Secure`, `HttpOnly`, and an appropriate `SameSite` policy; scope `Domain` and `Path` narrowly.
- Use HTTPS consistently; rotate identifiers after authentication and privilege changes.
- Enforce expiry, logout invalidation, and server-side authorization on every protected request.
- Use CSRF tokens or other appropriate defenses for state-changing requests; do not rely on `SameSite` alone.

## What I learned

The reported note-taking exercise covered cookie attributes and the distinction between browser-held identifiers and server-side session state. Session IDs must be protected like credentials.

## Limitations and lessons learned

No actual cookie configuration, browser behavior, session rotation, or logout invalidation was supplied as evidence. Browser policies vary, and the example headers above are illustrative only.

## Suggested future exercises

In a local application, inspect a synthetic cookie's attributes in browser developer tools and verify its behavior across HTTP/HTTPS, same-site, and logout flows. Use dummy data only.
