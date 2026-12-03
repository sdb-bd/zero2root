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
