# Day 2 — Networking Fundamentals

## Learning objectives

- Relate the OSI model to the practical TCP/IP model.
- Distinguish IPv4 addresses from link-layer MAC addresses.
- Describe TCP, UDP, ARP, a default gateway, and network interfaces.
- Inspect local addresses, routes, neighbors, connectivity, and sockets.

## Concepts

### OSI and TCP/IP models

| OSI layer | Example concerns | Rough TCP/IP mapping |
| --- | --- | --- |
| 7 Application | HTTP, DNS, SSH | Application |
| 6 Presentation | Encoding, encryption formats | Application |
| 5 Session | Dialog/session management | Application |
| 4 Transport | TCP, UDP, ports | Transport |
| 3 Network | IP addressing and routing | Internet |
| 2 Data link | Ethernet, Wi-Fi, MAC, local delivery | Link |
| 1 Physical | Signals and media | Link |

These are conceptual models, not a strict one-to-one mapping for every protocol.

### Addresses, protocols, and routing

- An **IPv4 address** is a 32-bit logical address assigned to an interface. A **MAC address** is a link-layer identifier used for local-link delivery; it is not a reliable global identity.
- **Private IPv4 ranges** are `10.0.0.0/8`, `172.16.0.0/12`, and `192.168.0.0/16`. Public addresses are globally routed subject to allocation and policy. NAT is common but is not synonymous with a firewall.
- **TCP** is connection-oriented and provides ordered, reliable byte-stream delivery. **UDP** is datagram-based and does not provide TCP's delivery guarantees; applications may add their own.
- TCP's three-way handshake is **SYN → SYN-ACK → ACK**. It establishes transport state; it does not authenticate the user or encrypt application data.
- **ARP** resolves an IPv4 next-hop address to a link-layer address on a local link. The neighbor table caches recent mappings.
- A **default gateway** is the next hop used when no more-specific route matches a destination.
- A **network interface** may be physical, virtual, loopback, or tunnel-based.

## Commands

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `ip addr` | Shows interface addresses and state. | Checking local addressing. | Interface names, flags, and assigned addresses. |
| `ip route` | Shows the IPv4 routing table. | Finding connected routes and the default route. | Routes with prefixes and next hops; a default route may be absent. |
| `ip neigh` | Shows the local IPv4 neighbor cache. | Checking recent ARP/neighbor resolution. | Entries may be `REACHABLE`, `STALE`, `INCOMPLETE`, or absent. |
| `ping -c 4 127.0.0.1` | Sends four ICMP echo requests to loopback. | Testing local IP-stack reachability. | Replies if permitted; packet loss or an error is also possible. |
| `ss -tunap` | Lists TCP/UDP sockets with numeric addresses and processes where permitted. | Inspecting local socket state. | Socket rows; process details may require elevated privileges. |

**What:** Inspect the local network configuration. **Why:** Confirm the interface, route, and neighbor state before diagnosing a remote connection. **When:** On a host you administer. **Expected behavior:** Results reflect the current host and can change over time; an empty neighbor table does not necessarily indicate a fault.

## Practical exercises

1. Run `ip addr`, then identify loopback and any active interfaces.
2. Run `ip route` and explain which route would be selected for an external destination.
3. Run `ip neigh` before and after contacting a permitted local network peer.
4. Run `ping -c 4 127.0.0.1`; separately test a host only if you are authorized and know ICMP is expected.
5. Run `ss -tunap` and distinguish listening sockets from established connections.

Do not publish unredacted public IPs, hostnames, or local details if they are sensitive to your environment.

## Key takeaways

- IP addressing and routing operate beyond the local link; MAC/neighbor resolution is local-link scoped.
- A ping failure can reflect filtering or policy rather than total unreachability.
- TCP connection establishment is not proof of application-layer health.

## Common mistakes

- Treating MAC addresses as globally unique, permanent identities.
- Assuming private addresses are inherently secure.
- Assuming every interface or route is physical or internet-facing.
- Equating an unanswered ping with a confirmed outage.

## Knowledge check

1. What is the role of a default gateway?
2. What are the TCP handshake flags, in order?
3. Why might `ip neigh` not show an entry for a host you have not contacted recently?
