# Week 2 — Web Application Security

This week documents reported practical learning in a controlled Kali Linux virtual machine, covering HTTP, cookies and sessions, Burp Suite, SQL injection, cross-site scripting (XSS), access control, and authentication security. It is an educational portfolio record—not a real-world penetration test or a claim of expert proficiency.

## Learning objectives

- Understand web request/response behavior, browser state, and TLS at a foundational level.
- Inspect local web traffic using curl and Burp Suite in a deliberately scoped environment.
- Recognize common web application weaknesses and explain defensive coding practices.
- Apply authorization, safe output rendering, parameterized database queries, and password hashing concepts.
- Report exercises and assessment results accurately, with limitations.

## Schedule

| Day | Topic | Guide |
| --- | --- | --- |
| 1 | HTTP/HTTPS fundamentals | [Day 1](day-01-http-https/README.md) |
| 2 | Cookies and sessions | [Day 2](day-02-cookies-sessions/README.md) |
| 3 | Burp Suite fundamentals | [Day 3](day-03-burp-suite/README.md) |
| 4 | SQL injection | [Day 4](day-04-sql-injection/README.md) |
| 5 | Cross-site scripting (XSS) | [Day 5](day-05-xss/README.md) |
| 6 | IDOR and access control | [Day 6](day-06-idor-access-control/README.md) |
| 7 | Authentication security | [Day 7](day-07-authentication-security/README.md) |

## Environment and evidence

The reported exercises were performed in Kali Linux running in VirtualBox. The repository is in WSL Ubuntu; these are separate environments. The Kali lab files and exact command transcripts were not supplied or assumed to exist in this repository. No cookies, credentials, source files, screenshots, or raw HTTP responses are included.

Each day guide distinguishes reported exercises from illustrative examples and suggested future practice. Examples are not presented as captured output or as the exact code used in the lab.

## Assessment results

| Day | Reported quiz result |
| --- | --- |
| 1 | 5/5 |
| 2 | 5/5 |
| 3 | 5/5 |
| 4 | 5/5 |
| 5 | 5/5 |
| 6 | 4/5 |
| 7 | Completed; no day score supplied |
| Final assessment | 10 questions, 10 correct, 0 incorrect; 10/10 (100%) |

These are reported learning assessment results, not evidence that an application passed a security test.

## Portfolio report

See the [Week 2 security assessment report](reports/week-02-security-assessment.md) for scope, activities, lessons, controls studied, limitations, and recommendations.

## Responsible practice

Use Burp Suite, curl, and security demonstrations only against localhost, systems you own, or targets for which you have explicit authorization and a defined scope. Do not copy real credentials, session tokens, cookies, personal data, or sensitive responses into public documentation. Follow applicable laws, platform terms, and lab rules.
