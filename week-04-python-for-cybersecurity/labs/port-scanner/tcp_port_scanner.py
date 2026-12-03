import errno
import os
import socket


TARGET = "127.0.0.1"
PORTS = (22, 80, 443, 8000, 5000)
TIMEOUT_SECONDS = 1.0


def scan_port(target: str, port: int) -> str:
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        scanner.settimeout(TIMEOUT_SECONDS)
        result = scanner.connect_ex((target, port))
        if result == 0:
            return "OPEN"
        if result == errno.ECONNREFUSED:
            return "CLOSED"
        return f"ERROR ({os.strerror(result)})"
    except socket.timeout:
        return "TIMEOUT"
    except OSError as error:
        return f"ERROR ({error})"
    finally:
        scanner.close()


def main() -> None:
    print(f"TCP connect checks for {TARGET}")
    for port in PORTS:
        print(f"{port}/tcp: {scan_port(TARGET, port)}")


if __name__ == "__main__":
    main()
