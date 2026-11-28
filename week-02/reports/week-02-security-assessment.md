# Week 2 — Web Application Security Assessment Report

**Assessment type:** Controlled educational lab exercises

**Environment:** Kali Linux running in VirtualBox, as reported

**Evidence status:** Activities and scores supplied by the learner; no original lab files, captures, or command transcripts were included in the repository

**Classification:** Learning portfolio documentation—not a real-world penetration test or production security audit

## Executive Summary

Week 2 focused on foundational web application security concepts and local demonstrations. Reported activities covered HTTP/HTTPS and response inspection, cookie/session notes, Burp Suite proxying to a local Python server, a local SQLite SQL injection comparison, a local HTML XSS exercise, a Python IDOR simulation, and a Python password-hashing demonstration.

The learner reported observing HTTP `200`, `301`, and `304` responses; comparing a `304` response with a `200` response after modifying request headers in the local Burp exercise; observing syntax errors with malformed input in a vulnerable SQLite query; observing unauthorized access in the vulnerable IDOR simulation; and successfully checking correct and incorrect password verification in the hashing demonstration. Exact requests, code, inputs, outputs, versions, and screenshots were not supplied, so the report does not infer specific headers, payloads, record identities, or output values.

These exercises support learning and do not establish that any production application was tested, that a complete penetration test occurred, or that a system is secure.

## Scope and Environment

### Scope

- Seven days of introductory web security learning.
- Reported local exercises and conceptual study described in the daily guides.
- Assessment results supplied for the daily quizzes and final assessment.

### Environment

- Kali Linux in VirtualBox was the reported practical environment.
- The Git repository is in WSL Ubuntu. These environments are separate; Kali files were not assumed to be present in WSL or copied into this repository.
- A local Python HTTP server at `127.0.0.1:8000` and Burp Proxy listener at `127.0.0.1:8080` were reported for Day 3.
- Python and SQLite were reported for the Day 4 exercise. A local HTML page and Python simulations were reported for Days 5–7.
- Tool versions, host configuration, exact source files, and original evidence were not provided.

## Methodology

This is a documentation of learner-reported educational exercises and concepts, not an independently conducted assessment. The report:

1. Records activities and results explicitly supplied by the learner.
2. Separates those reports from instructional code and command examples.
3. Does not fabricate command output, response headers, test data, vulnerabilities in real systems, or additional test results.
4. Treats examples as illustrative and confines demonstrations to local, synthetic data.
5. Notes gaps that prevent reproduction or stronger security conclusions.

No production targets, external systems, or real user accounts are in scope.

## Activities Performed

| Day | Reported activity |
| --- | --- |
| 1 — HTTP/HTTPS | Studied requests, responses, methods, status codes, headers, bodies, HTTPS/TLS, and redirects. Used curl to inspect headers and redirects; analyzed `200`, `301`, and `304` responses. |
| 2 — Cookies and sessions | Studied cookie/session distinctions, `Set-Cookie` and `Cookie`, `Secure`, `HttpOnly`, `SameSite`, session identifiers, and session security. Created sample notes. |
| 3 — Burp Suite | Used a proxy listener at `127.0.0.1:8080`, intercepted requests to a local Python HTTP server at `127.0.0.1:8000`, reviewed HTTP history, forwarded requests, used Repeater, and modified request headers. Reported a `304` response and a `200` response after changing request headers. |
| 4 — SQL injection | Created a local SQLite database and `students` table with sample records; compared a vulnerable concatenated Python query with a parameterized version. Reported syntax errors with malformed input and studied prevention. |
| 5 — XSS | Created a local HTML practice lab; compared `innerHTML` and `textContent`; observed HTML rendering versus plain-text rendering; studied stored, reflected, and DOM-based XSS and mitigations. |
| 6 — IDOR and access control | Created a Python simulation, tested three sample records, reported unauthorized access in vulnerable mode, and implemented ownership validation in secure mode. Studied least privilege and deny by default. |
| 7 — Authentication | Implemented and tested a local password-hashing demonstration using PBKDF2-HMAC-SHA256, a 16-byte random salt, 600,000 iterations, and `hmac.compare_digest`. Reported successful correct and incorrect password verification. Studied MFA concepts. |

## Findings and Lessons Learned

The exercises were educational demonstrations, not findings against a production system. Key lessons include:

- HTTP status and header observations are contextual; a response code does not establish application security.
- Session identifiers behave like bearer credentials and should be protected and lifecycle-managed.
- A proxy can expose and replay requests, so it must be scoped to a controlled client and target.
- SQL parameters keep values separate from query syntax; string concatenation can make input affect query structure.
- Safe DOM APIs and context-appropriate output handling reduce XSS risk.
- Authentication does not grant authorization to every object; access checks must be enforced server-side for each operation.
- Salted, computationally expensive password hashing reduces the utility of a database disclosure but does not replace account protections or MFA.

No exploitable production vulnerability, severity rating, or remediation verification is claimed.

## Security Controls Studied

- HTTPS/TLS and certificate validation
- Cookie flags and session lifecycle
- Local proxy scope and handling of sensitive requests
- Parameterized SQL queries and database least privilege
- Safe DOM APIs, output encoding, and defense-in-depth browser policy
- Server-side object ownership checks, least privilege, and deny by default
- Random salts, PBKDF2 parameters, constant-time comparison, MFA, and account rate limiting

These controls were studied or illustrated; they were not comprehensively implemented and independently audited in a production application.

## Skills Acquired

- Read HTTP request/response metadata and reason about status codes and redirects.
- Use curl and introductory Burp Suite features in a reported local lab.
- Compare unsafe and safer database query construction.
- Explain XSS data flow and safer browser rendering APIs.
- Model authentication versus authorization and object ownership checks.
- Describe salted password verification and MFA factors.
- Document technical work while distinguishing evidence, examples, and limitations.

This portfolio describes beginner-to-intermediate learning activities and is not a claim of expert proficiency.

## Assessment Results

| Assessment | Result |
| --- | --- |
| Day 1 quiz | 5/5 |
| Day 2 quiz | 5/5 |
| Day 3 quiz | 5/5 |
| Day 4 quiz | 5/5 |
| Day 5 quiz | 5/5 |
| Day 6 quiz | 4/5 |
| Day 7 quiz | Completed; no score supplied |
| Week 2 final assessment | 10 questions; 10 correct, 0 incorrect; 10/10 (100%) |

Scores are learner-reported educational assessment results. They are not security test results.

## Limitations

- This was a controlled educational lab, not a real-world penetration test or production security audit.
- No lab code, database, HTML, HTTP capture, screenshots, tool versions, or complete command transcript was supplied for independent verification.
- The Kali VM and WSL repository are separate environments. No assumption is made that lab artifacts were copied into the repository.
- Exact headers and causal details for the reported `304`/`200` comparison are unknown.
- The SQL syntax error and IDOR observations are reported at a high level; exact inputs and record outcomes are unavailable.
- The password-hashing demonstration's source, timing, storage format, and broader authentication controls were not supplied.
- No external target, real user account, production configuration, or remediation validation was assessed.

## Recommendations

1. Preserve sanitized source code and test notes from future local exercises in the repository only after reviewing them for credentials, cookies, personal data, and environment-specific secrets.
2. Record tool versions, exact local commands, test conditions, and redacted evidence so another reviewer can reproduce benign demonstrations.
3. Add focused local tests for parameterized database access, safe output rendering, per-object authorization, and password verification.
4. Use maintained libraries and current platform guidance for password storage, HTML sanitization, and authentication controls.
5. Keep Burp and other proxies bound to loopback for local exercises; use a dedicated test profile and synthetic data.
6. Continue practicing only on localhost, owned systems, or targets with explicit authorization and a written scope.
7. Treat quiz results as learning indicators, not as evidence of application security or professional qualification.

## Conclusion

Week 2 provided a structured introduction to web communication, browser state, proxy-based inspection, common injection risks, access control, and authentication defenses. The reported local exercises and assessments form a useful learning record. Their scope and evidence do not support claims about production security, penetration testing, or complete application assurance.
