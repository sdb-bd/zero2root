# Day 4 — Network Troubleshooting

## Learning objectives

- Diagnose a network issue from the local interface outward.
- Inspect addressing, routes, DNS, transport connectivity, and application behavior.
- Use evidence to separate symptoms from likely causes.
- Recognize common networking errors without over-interpreting them.

## Concepts

A useful sequence is: **confirm the symptom and scope → inspect interface/address → inspect route → test the next hop or known endpoint → check DNS → test TCP/application behavior → review relevant local state/logs → document findings**. Change one variable at a time and record timestamps and exact errors.

Common causes include an interface being down, missing or incorrect addressing, a missing route, DNS failure, a blocked port, a stopped service, TLS/certificate errors, proxy configuration, and application-layer failures. A successful lower-layer test does not guarantee higher-layer health.

## Commands

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `ip addr` | Inspects interface state and assigned addresses. | Start of local connectivity checks. | Lists interfaces and addresses; investigate absent or unexpected addresses. |
| `ip route` | Shows routes and next hops. | Checking how traffic should leave the host. | Shows matching routes; routing uses the most-specific matching prefix. |
| `ping -c 4 <authorized-host>` | Tests ICMP reachability to a named or numeric host. | Testing a permitted endpoint where ICMP is expected. | Replies or an explicit failure/timeout; filtering may explain no replies. |
| `getent ahosts example.com` | Resolves a name using configured system name-service sources. | Checking system-level name resolution. | One or more addresses or no result/error; local resolver configuration affects it. |
| `ss -tan` | Shows TCP sockets in numeric form. | Checking established or listening TCP state. | Rows with state and endpoints; no row is not a diagnosis by itself. |
| `curl -I --max-time 10 https://example.com/` | Requests response headers over HTTPS with a timeout. | Checking an authorized web endpoint. | HTTP headers or a DNS, connection, timeout, or TLS error. The endpoint is an illustrative public example; substitute an authorized endpoint. |
| `traceroute <authorized-host>` | Attempts to show network hops toward a destination. | Investigating path behavior when allowed. | Hop addresses or `*` for nonresponses; filtering and routing affect visibility. |

`<authorized-host>` is a placeholder, not a literal value. Commands and options can differ across distributions; some `traceroute` implementations require elevated privileges or offer different probe modes.

## Practical exercises

1. Confirm which interface has the expected address with `ip addr`.
2. Inspect `ip route`; identify the route that would match a destination.
3. Test name resolution with `getent ahosts <authorized-host>`.
4. If permitted, test ICMP and then test the relevant application with `curl` or an application client.
5. Inspect `ss -tan` for relevant connection states. Record exact errors and time.
6. If needed and authorized, use `traceroute` and treat missing hops as inconclusive.

**What:** Follow dependencies in order rather than repeatedly retrying. **Why:** Each check narrows the failure domain. **When:** A service appears unreachable or slow. **Expected behavior:** Each layer provides evidence, not necessarily a definitive root cause; escalate with collected evidence when the cause lies outside your control.

## Key takeaways

- Distinguish name resolution, routing, transport reachability, and application response.
- A timeout and a refusal are different symptoms: a refusal usually indicates an explicit response, while a timeout often means no response arrived in time.
- ICMP and traceroute can be filtered independently of the application being tested.

## Common mistakes

- Testing only with ping when ICMP is blocked by design.
- Assuming DNS is broken because one application fails; check the system resolver and the exact name.
- Treating a successful DNS lookup as proof the service is reachable.
- Changing several network settings at once and losing the ability to identify cause.

## Knowledge check

1. What is the value of testing an endpoint by both name and address, where appropriate?
2. What does a TCP refusal suggest compared with a timeout?
3. Why might `traceroute` show `*` for some hops even when the destination works?
