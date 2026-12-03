import errno
import socket
from datetime import datetime
from pathlib import Path


TARGETS = ("127.0.0.1",)
PORTS = (22, 80, 443, 8000, 5000)
CONNECT_TIMEOUT_SECONDS = 1.0
HTTP_TIMEOUT_SECONDS = 2.0
HTTP_HEADER_LIMIT = 8192
REPORT_PATH = Path(__file__).with_name("scan_report.txt")


def grab_local_http_banner(target: str, port: int) -> str | None:
    if target != "127.0.0.1" or port != 8000:
        return None

    request = (
        b"HEAD / HTTP/1.0\r\n"
        b"Host: 127.0.0.1\r\n"
        b"Connection: close\r\n"
        b"\r\n"
    )
    connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        connection.settimeout(HTTP_TIMEOUT_SECONDS)
        connection.connect((target, port))
        connection.sendall(request)

        response = bytearray()
        while len(response) < HTTP_HEADER_LIMIT:
            chunk = connection.recv(min(1024, HTTP_HEADER_LIMIT - len(response)))
            if not chunk:
                break
            response.extend(chunk)
            if b"\r\n\r\n" in response:
                break

        decoded = response.decode("iso-8859-1", errors="replace")
        for line in decoded.splitlines():
            if line.startswith("Server:"):
                return line.partition(":")[2].strip()
        return None
    finally:
        connection.close()


def scan_port(target: str, port: int) -> dict[str, object]:
    result: dict[str, object] = {
        "target": target,
        "port": port,
        "state": "",
        "detail": "",
        "banner": "",
    }
    scanner = None

    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(CONNECT_TIMEOUT_SECONDS)
        scanner.connect((target, port))
        result["state"] = "OPEN"
    except socket.timeout:
        result["state"] = "TIMEOUT"
        result["detail"] = "No connection response before the timeout"
    except ConnectionRefusedError:
        result["state"] = "CLOSED"
        result["detail"] = "Connection was actively refused"
    except OSError as error:
        if error.errno == errno.ECONNREFUSED:
            result["state"] = "CLOSED"
            result["detail"] = "Connection was actively refused"
        else:
            result["state"] = "ERROR"
            result["detail"] = str(error)
    finally:
        if scanner is not None:
            scanner.close()

    if result["state"] == "OPEN" and target == "127.0.0.1" and port == 8000:
        try:
            result["banner"] = grab_local_http_banner(target, port) or ""
        except socket.timeout:
            result["detail"] = "TCP connected; HTTP banner request timed out"
        except OSError as error:
            result["detail"] = f"TCP connected; HTTP banner error: {error}"

    return result


def write_report(results: list[dict[str, object]]) -> None:
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    with open(REPORT_PATH, "a", encoding="utf-8") as report:
        report.write(f"\nScan started: {timestamp}\n")
        for result in results:
            report.write(
                f"{result['target']}:{result['port']} "
                f"{result['state']}"
            )
            if result["banner"]:
                report.write(f" | HTTP Server: {result['banner']}")
            if result["detail"]:
                report.write(f" | Detail: {result['detail']}")
            report.write("\n")


def main() -> None:
    results: list[dict[str, object]] = []
    for target in TARGETS:
        for port in PORTS:
            result = scan_port(target, port)
            results.append(result)
            print(f"{target}:{port} {result['state']}")
            if result["banner"]:
                print(f"  HTTP Server: {result['banner']}")
            if result["detail"]:
                print(f"  Detail: {result['detail']}")

    write_report(results)
    print(f"Appended report to {REPORT_PATH}")


if __name__ == "__main__":
    main()
