# Day 5 — IPv4 Subnetting

## Learning objectives

- Convert between dotted-decimal masks and CIDR prefixes.
- Calculate network, broadcast, usable-host range, and address capacity.
- Use block size to find subnet boundaries.
- Verify calculations without confusing total and usable addresses.

## Concepts

IPv4 has 32 bits. A prefix such as `/24` indicates the number of leading network bits; the remaining bits identify host positions within that subnet. A subnet mask has contiguous `1` bits followed by `0` bits. For ordinary IPv4 subnets with prefixes `/0` through `/30`, the network address has all host bits zero and the broadcast address has all host bits one. Common usable-host calculations subtract these two addresses from the total. Special-purpose prefixes such as `/31` point-to-point links and `/32` host routes require different interpretation.

### Calculation method

1. Find the **interesting octet**: the first mask octet that is not `255`.
2. Compute the block size as `256 − mask octet`.
3. Locate the network boundary: the greatest block-size multiple not greater than the address octet.
4. Fill later octets with `0` for the network address and `255` for the broadcast address.
5. For a conventional subnet, usable hosts range from network + 1 through broadcast − 1.
6. Total addresses are `2^(32 − prefix)`; conventional usable hosts are total − 2.

## Worked examples

| Prefix | Mask | Block size / subnet boundary | Network address | First usable | Last usable | Broadcast | Total / usable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/24` | `255.255.255.0` | 256 in fourth octet | `192.168.10.0` | `192.168.10.1` | `192.168.10.254` | `192.168.10.255` | 256 / 254 |
| `/25` | `255.255.255.128` | 128 in fourth octet; boundaries 0, 128 | `192.168.10.128` for the example address `192.168.10.200/25` | `192.168.10.129` | `192.168.10.254` | `192.168.10.255` | 128 / 126 |
| `/22` | `255.255.252.0` | 4 in third octet; boundaries 0, 4, 8, … | `10.20.8.0` for the example address `10.20.11.34/22` | `10.20.8.1` | `10.20.11.254` | `10.20.11.255` | 1,024 / 1,022 |

All addresses above are **worked examples**, not lab observations. In `/22`, the third octet spans 8 through 11 because the block size is 4.

## Commands and purpose

| Command / method | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `ipcalc 192.168.10.200/25` | If installed, calculates a subnet breakdown. | Checking manual calculations. | Tool-specific display of network, mask, broadcast, and host range. |
| `ip -4 addr` | Displays configured IPv4 interface addresses and prefixes. | Inspecting the host's actual local configuration. | Addresses with CIDR prefixes; not a subnetting calculator. |
| Binary mask or block-size calculation | Derives subnet boundaries from the prefix. | Learning and verifying subnet math. | A mathematically consistent network and broadcast range. |

**What:** Calculate a prefix from the address and mask. **Why:** Determine which destinations are local and how many addresses are in a subnet. **When:** Planning or troubleshooting a network you are authorized to administer. **Expected behavior:** The result matches the prefix boundary and address count; independently verify arithmetic before applying network changes.

## Practical exercises

For each supplied address and prefix, write the mask, network, broadcast, usable range, and counts before checking with a calculator:

1. `192.168.1.77/24`
2. `192.168.1.200/25`
3. `10.4.7.19/22`

Do not infer that a real organization uses these example networks; they are reserved private address space.

## Practice questions

1. For `172.16.5.44/24`, find network, broadcast, usable range, and total/usable counts.
2. For `192.168.2.130/25`, find network, broadcast, usable range, and total/usable counts.
3. For `10.0.6.10/22`, find the third-octet block boundary, network, broadcast, usable range, and counts.

## Answers

1. `172.16.5.0`; broadcast `172.16.5.255`; usable `172.16.5.1–172.16.5.254`; 256 total, 254 conventionally usable.
2. `/25` has a block size of 128 in the fourth octet. Network `192.168.2.128`; broadcast `192.168.2.255`; usable `192.168.2.129–192.168.2.254`; 128 total, 126 conventionally usable.
3. `/22` mask is `255.255.252.0`; the third-octet block size is 4. Network `10.0.4.0`; broadcast `10.0.7.255`; usable `10.0.4.1–10.0.7.254`; 1,024 total, 1,022 conventionally usable.

**Reported practical result:** The Week 1 Day 5 subnetting assessment score was **50/50**. The score is a supplied observation; no assessment questions or independent validation are included here.

## Key takeaways

- Prefix length determines the number of network and host bits.
- Block size helps identify boundaries in the interesting octet.
- Traditional usable-host subtraction does not apply unchanged to `/31` and `/32`.

## Common mistakes

- Subtracting two from the address count without identifying special prefixes.
- Choosing the next boundary instead of the greatest boundary at or below the address.
- Treating a mask's decimal octet as a host count.
- Forgetting that later octets are all zero in the network address and all 255 in the broadcast address for these examples.

## Knowledge check

1. How many total addresses are in a `/25`?
2. What is the third-octet block size for a `/22`?
3. Why are `/31` and `/32` special cases?
