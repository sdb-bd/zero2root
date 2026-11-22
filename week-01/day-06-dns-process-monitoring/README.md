# Day 6 — DNS and Process Monitoring

## Learning objectives

- Describe a typical DNS lookup and common record types.
- Use system and DNS-specific lookup tools appropriately.
- Inspect processes, parent processes, CPU, and memory use.
- Distinguish the SSH authentication agent from the SSH server.

## Concepts

### DNS resolution and records

A client commonly checks local sources (such as a hosts file and configured resolver path), then queries a recursive resolver. The resolver may answer from cache or contact authoritative DNS servers. Actual resolution depends on system configuration, caches, DNSSEC policy, and application behavior.

| Record | Purpose |
| --- | --- |
| `A` | Maps a name to an IPv4 address. |
| `AAAA` | Maps a name to an IPv6 address. |
| `CNAME` | Alias from one name to another canonical name; other data restrictions apply at the alias owner name. |
| `MX` | Mail exchanger hostnames with preference values. |
| `NS` | Nameservers delegated for a zone. |
| `TXT` | Text data used for varied purposes, including domain-verification and email-policy records. |

### Processes and resource use

A process is a running program instance. The **PID** identifies it on a host; the **PPID** identifies its parent process. PIDs can be reused after a process exits. CPU and memory figures are samples with tool-specific semantics; one snapshot does not necessarily indicate sustained load.

**SSH agent vs SSH server:** `ssh-agent` holds or brokers access to client-side authentication keys for a user's session. `sshd` is the server daemon that accepts inbound SSH connections. An agent process is not an SSH server, and an inactive `sshd` unit does not establish whether other SSH implementations or access paths exist.

## Commands

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `dig example.com A` | Queries DNS for an A record. | Examining DNS answers and response metadata. | DNS response sections or an error; resolver and network policy affect results. |
| `nslookup example.com` | Performs a basic name lookup. | On systems where `nslookup` is available. | Resolver and answer information in implementation-specific format. |
| `getent ahosts example.com` | Resolves via the system's configured name-service mechanisms. | Checking what many system applications see. | One or more addresses or no successful result. |
| `ps aux` | Lists processes in BSD-style format with resource columns. | A process snapshot and broad inventory. | Rows including user, PID, CPU, memory, and command. |
| `ps -ef` | Lists processes in a different standard format, including PPID. | Inspecting process ancestry. | Rows with UID, PID, PPID, start time, and command. |
| `top` | Interactive live process/resource view. | Observing changing CPU and memory use. | Refreshing summary and process list; press `q` to exit. |
| `ps aux \| grep '[s]sh'` | Filters a process listing for SSH-related command text. | A quick, imperfect search. | Matching command lines; patterns can miss or misclassify processes. |

**What:** Query resolution or inspect processes. **Why:** Verify name-to-address behavior and identify running workloads. **When:** Diagnosing lookup failures or resource use. **Expected behavior:** Output is a snapshot shaped by the local resolver, permissions, load, and process lifetime. Avoid publishing full command lines when they may contain sensitive arguments.

## Practical exercises

1. Compare `dig example.com A` and `getent ahosts example.com`; explain why their results or paths may differ.
2. If available, query AAAA and MX records using `dig example.com AAAA` and `dig example.com MX`.
3. Review `ps aux` and `ps -ef`; identify a process and its PPID without terminating it.
4. Run `top`, observe the changing process list, and exit with `q`.
5. Search for `ssh-agent` and `sshd` separately. Do not infer server exposure from an agent process.

**Reported practice:** Process monitoring with `ps aux`, `ps -ef`, and `top` was reported for Day 6. No process output or resource measurements were supplied, so none are claimed here.

## Key takeaways

- DNS records are purpose-specific; a successful A lookup does not prove an application works.
- `getent` follows system name-service configuration, while `dig` directly examines DNS behavior.
- Process lists and resource use are time-sensitive; protect potentially sensitive command-line arguments.

## Common mistakes

- Assuming every resolver uses the same server or cache.
- Treating DNS failure as proof that a hostname has no records.
- Confusing SSH agent (`ssh-agent`) with SSH server (`sshd`).
- Treating a single high CPU reading as proof of sustained resource exhaustion.

## Knowledge check

1. Which record maps a name to IPv6?
2. What does PPID represent?
3. Why is `getent` useful alongside `dig`?
4. What is the difference between `ssh-agent` and `sshd`?
