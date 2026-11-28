# Day 7 — Authentication Security

## Learning objectives

- Explain salted password hashing and password verification.
- Describe PBKDF2-HMAC-SHA256 and the supplied demonstration parameters.
- Understand constant-time comparison, MFA factors, and account protection.
- Identify what a local password-hashing demonstration does not prove.

## Core concepts

Passwords should not be stored in plaintext or reversibly encrypted for routine authentication. A password-hashing scheme derives a verifier using a per-password random salt and a deliberately expensive work factor. The salt is not a secret; it prevents identical passwords from having identical stored hashes and makes precomputed hash tables less useful. A database must store the algorithm and parameters needed to verify and migrate the record.

The reported demonstration used **PBKDF2-HMAC-SHA256**, **600,000 iterations**, and a **16-byte random salt**, then verified passwords using `hmac.compare_digest`. PBKDF2 is a password-based key derivation function. Work factors should be selected and reviewed against current platform guidance and the deployment's performance budget; parameters can age as hardware changes.

`hmac.compare_digest` is designed to avoid content-dependent short-circuit comparison behavior for supported inputs. It does not by itself make an authentication system secure.

**Multi-factor authentication (MFA)** combines distinct factor categories: something known (password or PIN), something possessed (security key or authenticator device), and something inherent (biometric). Two passwords are still one factor category. TOTP codes are time-based possession factors, while phishing-resistant security keys provide stronger protection against credential phishing when correctly deployed.

## Tools and environment

- **Reported environment:** Kali Linux in VirtualBox.
- **Reported activity:** Implemented and tested a local Python password-hashing demonstration.
- **Reported parameters:** PBKDF2-HMAC-SHA256, 600,000 iterations, 16-byte random salt, and `hmac.compare_digest`.
- **Reported verification:** Both correct and incorrect password attempts were tested successfully.
- Exact source, Python version, outputs, timing, or storage format were not supplied.

## Practical exercises performed

The learner reported implementing the local password-hashing demo and successfully verifying both a correct password and an incorrect one. The report does not claim the timing, exact digest, source file, or production suitability of the implementation.

## Commands and code examples

The following concise Python example illustrates the reported primitives. It does not print, persist, or embed a password, salt, or derived verifier. The iteration count matches the supplied demonstration; production systems should use a maintained password-hashing library and current guidance.

```python
import hashlib
import hmac
import secrets

ITERATIONS = 600_000
SALT_BYTES = 16


def derive_verifier(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS,
    )


def create_record(password: str) -> tuple[bytes, bytes]:
    salt = secrets.token_bytes(SALT_BYTES)
    verifier = derive_verifier(password, salt)
    return salt, verifier


def verify_password(password: str, salt: bytes, stored_verifier: bytes) -> bool:
    candidate = derive_verifier(password, salt)
    return hmac.compare_digest(candidate, stored_verifier)
```

In a real store, persist a versioned encoding containing the algorithm, parameters, salt, and verifier. Do not persist the password. On successful login, a system can re-derive and update a verifier when parameters need migration. A library with a password-hashing format and migration support is generally preferable to bespoke storage code.

| Command | What / Why | When | Expected behavior |
| --- | --- | --- | --- |
| `python3 --version` | Displays the active Python version. | Confirming the runtime for a local demonstration. | A version string if Python 3 is installed. |
| `python3 path/to/password_demo.py` | Runs a local demonstration script if present. | Repeating the exercise in the lab. | Script-specific result; the original file was not supplied in this repository. |

These commands are examples only. No package installation or script execution is claimed here.

## Expected observations

For a fixed salt and parameter set, the same input password derives the same verifier; a different password should fail verification. A fresh random salt normally differs between records even for the same password. The learner reported successful correct and incorrect verification checks; no raw values or additional test cases are claimed.

## Security implications

If a password database is exposed, salts do not make weak passwords safe; the work factor raises the cost of offline guessing. Weak or reused passwords, inadequate rate controls, recovery-flow weaknesses, and phishing can still undermine authentication. MFA can reduce account takeover risk, but factors and recovery paths must be secured.

## Defensive recommendations

- Prefer a maintained password-hashing library and store algorithm, salt, and parameters with each verifier.
- Use a unique cryptographically random salt per password and tune work factors using current guidance and load testing.
- Apply rate limiting and monitoring without creating easy denial-of-service conditions.
- Offer phishing-resistant MFA where practical; secure enrollment, recovery, and factor replacement.
- Avoid logging passwords, MFA codes, session tokens, or derived credentials.
- Use breached-password screening and support long, unique passwords with password managers.

## What I learned

The reported exercise implemented salted PBKDF2-HMAC-SHA256 verification and tested correct and incorrect attempts. It introduced random salts, configurable work factors, and constant-time comparison, alongside MFA and account-protection concepts.

## Limitations and lessons learned

No source file, runtime version, actual test output, timing, storage encoding, rate-limiting behavior, or MFA implementation was supplied. A successful local demonstration is not a production security review and does not establish that the chosen iteration count remains optimal.

## Suggested future exercises

Use a maintained password-hashing package in a local test project; document its version, stored format, parameter migration path, and rate-limit behavior. Keep the exercise synthetic and never commit password material or verifier records.
