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
    response = bytearray()
    while len(response) < 8192:
        chunk = connection.recv(min(1024, 8192 - len(response)))
        if not chunk:
            break
        response.extend(chunk)
        if b"\r\n\r\n" in response:
            break

decoded = response.decode("iso-8859-1", errors="replace")

for line in decoded.splitlines():
    if line.startswith("Server:"):
        print(line)
