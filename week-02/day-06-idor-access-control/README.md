# Day 6 — IDOR and Access Control

## Learning objectives

- Explain insecure direct object reference (IDOR) and its relationship to broken access control.
- Distinguish authentication from authorization.
- Apply ownership validation, least privilege, and deny-by-default reasoning.
- Understand why unpredictable identifiers alone are not authorization.

## Core concepts

**Authentication** establishes or verifies an identity. **Authorization** determines whether that identity may perform a specific action on a specific resource. **IDOR** describes a broken access-control condition where an application exposes a direct object reference (such as a record identifier) and fails to verify the caller's permission for that object. The identifier need not be numeric or predictable for authorization to be required.

An application should derive the actor from its trusted authentication context and check ownership or an explicit permission for every requested object and operation. Client-supplied user IDs are not authoritative. **Least privilege** limits what an identity or component can do; **deny by default** rejects access unless an explicit rule grants it.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported activity:** Python IDOR simulation with three sample records, vulnerable and secure modes.
- **Reported result:** Unauthorized access was observed in vulnerable mode; ownership validation was implemented for secure mode.
- The code, identities, record contents, and individual test outcomes were not supplied. The minimal code below is an illustrative pattern, not the lab implementation or a reproduced result.

## Practical exercises performed

The learner reported testing three sample records in a Python simulation, observing unauthorized access in vulnerable mode, then adding ownership validation in secure mode. No record identifiers or private data are reproduced.

## Commands and code examples

This small in-memory illustration shows the authorization check. It uses fictional data and is not an executable web application:

```python
records = {
    1: {"owner_id": "user-a", "value": "Example record A"},
    2: {"owner_id": "user-b", "value": "Example record B"},
    3: {"owner_id": "user-a", "value": "Example record C"},
}


def get_record_for_owner(record_id: int, authenticated_user_id: str):
    record = records.get(record_id)
    if record is None:
        return None
    if record["owner_id"] != authenticated_user_id:
        return None
    return record
```

Here, `authenticated_user_id` must come from trusted server-side authentication state, not from a request parameter supplied by the caller. A real application may return a consistent not-found response for absent and unauthorized records to reduce information leakage, while still logging decisions appropriately.

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `python3 --version` | Displays the selected Python version. | Confirming the runtime before a local simulation. | A version string if installed. |
| `python3 path/to/local_simulation.py` | Runs a local Python file. | Executing the actual simulation if it is available. | Behavior depends on that file; no such lab file was provided in this repository. |

The second command is a template, not an instruction to create or assume a missing file.

## Expected observations

An authorized owner should receive only records permitted by the application policy. A request for another owner's record should be denied by the server-side authorization check. These are expected properties of the illustrative function, not additional recorded test results.

## Security implications

Broken object-level authorization can expose, modify, or delete another user's data even when login is required. Hiding buttons in the client or using random identifiers does not replace server-side authorization. Different response behavior can also disclose whether a record exists.

## Defensive recommendations

- Perform a server-side authorization check for every object and operation.
- Derive the actor from trusted authentication state; never trust a client-supplied owner ID.
- Use least privilege and deny by default.
- Test cross-user access for read, update, and delete paths using synthetic accounts and records.
- Consider response consistency and securely log denied access without logging sensitive data.

## What I learned

The reported simulation contrasted unauthorized record access in a vulnerable mode with ownership validation in a secure mode. This illustrates that authentication alone does not grant authorization to every record.

## Limitations and lessons learned

Exact implementation and per-record outcomes were not supplied. The examples do not establish that a real web application was tested, and they do not represent a production-ready authorization framework.

## Suggested future exercises

Extend a local simulation with separate synthetic users and read/update/delete operations. Write tests for owner access, non-owner denial, missing records, and unauthenticated requests; do not use real accounts or data.
