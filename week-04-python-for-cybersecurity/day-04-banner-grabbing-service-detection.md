# Day 4 — Banner Grabbing & Service Detection

## Learning objectives

- Explain basic HTTP banner inspection using a `HEAD` request.
- Send a complete request with `sendall()` and read response bytes.
- Decode response data and inspect lines using string methods.
- Recognize the limits and reliability of banner-based service identification.

## Topics covered

HTTP `HEAD`, TCP sockets, `sendall()`, `recv()`, `decode()`, `splitlines()`, `startswith()`, server headers, and service-banner limitations.

## Important concepts

HTTP `HEAD` asks for response metadata without the representation body, similar to `GET` in intent. A minimal HTTP/1.0 request should contain a request line, headers, and a blank line that terminates the headers. `sendall()` transmits the request bytes; `recv()` reads response bytes. After decoding, `splitlines()` separates lines and `startswith()` can locate a `Server:` header.

A server banner is a self-reported string. It can be absent, customized, proxied, or misleading, and should not be treated as verified software inventory or evidence of vulnerability.

## Commands and explanations

The reported local service was on port `8000`. A representative command to start Python's simple HTTP server is:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

**What:** Serves the current directory over HTTP on loopback port 8000. **Why:** Provides a local test endpoint for the banner exercise. **When:** In a disposable directory with no sensitive files. **Expected behavior:** The server waits for local HTTP requests and logs them; this is a development server, not production software.

To run the banner example in another terminal:

```bash
python3 http_banner.py
```

It connects only to `127.0.0.1:8000`.

## Practical lab

The learner reported sending an HTTP `HEAD` request and detecting `SimpleHTTP/0.6 Python/3.14.8` on local port `8000`. The source code below is a minimal runnable example of that activity, not the original lab file.

### `labs/banner-grabbing/http_banner.py`

```python
import socket


HOST = "127.0.0.1"
PORT = 8000
REQUEST = (
    b"HEAD / HTTP/1.0\r\n"
    b"Host: 127.0.0.1\r\n"
    b"Connection: close\r\n"
    b"\r\n"
)

with socket.create_connection((HOST, PORT), timeout=2.0) as connection:
    connection.sendall(REQUEST)
    response = connection.recv(8192).decode("iso-8859-1", errors="replace")

for line in response.splitlines():
    if line.startswith("Server:"):
        print(line)
```

**What:** Connects to the local HTTP endpoint, sends `HEAD`, decodes the response header bytes, and prints a `Server:` line if present. **Why:** Practice basic service-banner inspection. **When:** Against the local test service only. **Expected behavior:** If the service returns that header, the line is displayed; otherwise, no banner line may be printed. Network and protocol errors are not hidden by this minimal teaching example.

## Results and observations

The reported detected banner was **`SimpleHTTP/0.6 Python/3.14.8`** on local port `8000`. This is a learner-supplied result; no raw response capture was provided. It describes the banner observed, not independently verified version information.

## Investigation findings

The exercise identified an HTTP server banner from the local service. A banner alone cannot confirm the exact implementation or patch level and should not be used as a vulnerability conclusion.

## Lessons learned

- HTTP headers are text carried within a protocol response.
- A `HEAD` response normally omits a response body.
- Service banners can assist inventory but may be inaccurate or intentionally hidden.
- Loopback binding keeps this example scoped to the local machine.

## Common mistakes and corrections

- **Mistake:** Sending a request without the terminating blank line. **Correction:** End HTTP headers with `\r\n\r\n`.
- **Mistake:** Decoding arbitrary bytes as UTF-8 unconditionally. **Correction:** Use a suitable encoding strategy and handle decode errors.
- **Mistake:** Treating a banner as verified software identity. **Correction:** Corroborate through authorized configuration or asset evidence.
- **Mistake:** Running an HTTP server in a directory containing private files. **Correction:** Use a clean, disposable directory.

## Assessment

No separate Day 4 score was supplied. See [Day 7 — Final Assessment](day-07-final-assessment.md).

## Skills gained

HTTP request construction, TCP data transfer, response decoding, header-line parsing, and cautious service identification.
