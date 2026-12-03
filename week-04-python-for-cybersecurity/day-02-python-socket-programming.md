# Day 2 — Python Socket Programming

## Learning objectives

- Distinguish TCP from UDP at a foundational level.
- Create IPv4 TCP sockets with `AF_INET` and `SOCK_STREAM`.
- Explain the server lifecycle and the client connection lifecycle.
- Send and receive bytes safely in a loopback exercise.

## Topics covered

TCP and UDP fundamentals; `socket.socket()`, `bind()`, `listen()`, `accept()`, `connect()`, `sendall()`, `recv()`, `decode()`, and `close()`.

## Important concepts

TCP is a connection-oriented byte stream with ordered delivery and retransmission behavior. UDP sends independent datagrams and does not provide TCP's connection or delivery guarantees. `AF_INET` selects IPv4 addressing; `SOCK_STREAM` selects a stream socket, commonly TCP.

A TCP server binds to a local address and port, listens for connections, accepts a connection, and exchanges bytes. A client connects to the server. `sendall()` continues sending until the supplied bytes have been sent or an error occurs. `recv()` returns bytes and may return fewer bytes than requested; applications must define message framing for larger protocols. `decode()` converts bytes to text using an encoding.

## Commands and explanations

Run the examples from the lab directory. Open two terminals in the same environment.

| Command | What / Why | When | Expected behavior |
|---|---|---|---|
| `python3 server.py` | Starts a local TCP listener on `127.0.0.1:5000`. | First terminal, before the client. | Waits for one connection and prints the received message. |
| `python3 client.py` | Connects to the local listener, sends a message, and reads a reply. | Second terminal while the server is listening. | Prints the decoded server response, then closes the client socket. |

Port `5000` is the reported exercise port. If it is already in use, the bind can fail; do not terminate an unrelated process to free it.

## Practical lab

The reported exercise built and tested a TCP server and client using `127.0.0.1:5000`; successful client/server communication was reported. The examples below are a small, runnable representation of that exercise. They are not asserted to be the original files or exact message text.

### `labs/tcp-client-server/server.py`

```python
import socket


HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Listening on {HOST}:{PORT}")

    connection, address = server.accept()
    with connection:
        message = connection.recv(1024).decode("utf-8")
        print(f"Received a message from {address}: {message}")
        connection.sendall(b"Message received")
```

### `labs/tcp-client-server/client.py`

```python
import socket


HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(b"Hello from the local client")
    response = client.recv(1024).decode("utf-8")
    print(response)
```

The context managers close sockets when their blocks finish, including when an exception occurs. This server accepts one client and uses one `recv()` call; it is a learning example, not a general-purpose server or a robust framed protocol.

## Results and observations

The reported result was successful communication between a TCP client and server on `127.0.0.1:5000`. The exact observed terminal output was not supplied, so none is reproduced as evidence.

## Investigation findings

This was a local programming exercise, not a network security test. Binding to loopback limits access to the local host under normal routing behavior.

## Lessons learned

- TCP sockets exchange bytes; applications decide how to encode and frame messages.
- A server must be listening before a client can connect.
- `recv()` is not guaranteed to return a whole application message in one call.
- Close sockets after use; context managers simplify cleanup.

## Common mistakes and corrections

- **Mistake:** Binding to all interfaces unintentionally. **Correction:** Use `127.0.0.1` for a local-only lab.
- **Mistake:** Sending a `str` directly. **Correction:** Encode it to bytes first.
- **Mistake:** Assuming one `recv()` returns an arbitrary complete message. **Correction:** Define framing and loop for production protocols.
- **Mistake:** Starting the client before the server. **Correction:** Start the listener first and handle connection errors.

## Assessment

No separate Day 2 score was supplied. See [Day 7 — Final Assessment](day-07-final-assessment.md).

## Skills gained

IPv4 TCP socket creation, local binding, listening, accepting connections, client connection, byte transfer, decoding, and resource cleanup.
