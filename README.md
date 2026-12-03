# zero2root

**zero2root** is a cybersecurity learning portfolio documenting foundational study, practical exercises, and lab observations. It is maintained as a transparent record of learning—not as a claim of professional experience, certification, or comprehensive security testing.

## Learning objectives

- Build a reliable foundation in Linux administration, networking, and IPv4.
- Learn to use common diagnostic and security tools, understanding both their output and limitations.
- Practice authorized, scoped security assessments and document evidence accurately.
- Communicate technical findings with clear methods, limitations, and actionable recommendations.

## Week 1 progress

| Day | Topic | Portfolio status |
| --- | --- | --- |
| 1 | Linux fundamentals | Learning guide |
| 2 | Networking fundamentals | Learning guide |
| 3 | Nmap basics | Learning guide; examples are illustrative |
| 4 | Network troubleshooting | Learning guide |
| 5 | IPv4 subnetting | Learning guide; reported assessment: **50/50** |
| 6 | DNS and process monitoring | Learning guide; process-monitoring practice reported |
| 7 | Linux security and hardening | Learning guide; reported point-in-time lab observations and **10/10** final assessment |

Assessment scores and practical observations above were supplied for this portfolio. They are not independently reproduced or represented as a full system-security assessment.

## Skills practiced

- Linux filesystem navigation, permissions, ownership, users, and processes
- IPv4 addressing, subnetting, routing, DNS, and TCP/UDP fundamentals
- Introductory Nmap concepts and safe scan scoping
- Service, socket, firewall, and system-log inspection
- Structured troubleshooting and evidence-based security reporting

The guides include commands and exercises for study. A command appearing in a guide does not, by itself, mean it was run in the lab.

## Repository navigation

- [Week 1 overview](week-01/README.md)
- [Week 2 overview — Web Application Security](week-02/README.md)
- [Week 3 — SOC Operations & Security Monitoring](week-03-soc-operations/README.md)
- [Week 4 — Python for Cybersecurity](week-04-python-for-cybersecurity/README.md)
- Day guides:
  - [Day 1 — Linux fundamentals](week-01/day-01-linux-fundamentals/README.md)
  - [Day 2 — Networking fundamentals](week-01/day-02-networking-fundamentals/README.md)
  - [Day 3 — Nmap basics](week-01/day-03-nmap-basics/README.md)
  - [Day 4 — Network troubleshooting](week-01/day-04-network-troubleshooting/README.md)
  - [Day 5 — IPv4 subnetting](week-01/day-05-subnetting/README.md)
  - [Day 6 — DNS and process monitoring](week-01/day-06-dns-process-monitoring/README.md)
  - [Day 7 — Linux security and hardening](week-01/day-07-linux-security-hardening/README.md)
- [Week 1 security audit report](reports/week-01-security-audit.md)

## Tools and environment

The documentation covers common Linux command-line tools including `ip`, `ping`, `ss`, `curl`, `getent`, `traceroute`, Nmap, `dig`, `nslookup`, `ps`, `top`, `systemctl`, `journalctl`, `dmesg`, UFW, and nftables. Tool availability and output vary by distribution, permissions, network, and lab configuration.

The reported Day 7 findings include VirtualBox-related kernel messages and a DHCP socket on a private lab network. The exact distribution, versions, and complete machine configuration were not recorded here.

## Responsible use

Only scan systems and networks that you own or are explicitly authorized to test. Obtain permission, define the scope, use conservative settings, and follow applicable laws and lab rules. Do not use the examples in this repository to probe public or third-party systems without authorization.

## Web Application Security

Week 2 documents foundational study and controlled local exercises in HTTP, browser sessions, Burp Suite, SQL injection, XSS, access control, and authentication security. See the [Week 2 overview](week-02/README.md).
