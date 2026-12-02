import re
from collections import Counter
from pathlib import Path


LOG_FILE = Path(__file__).with_name("auth.log")
FAILURE_PATTERN = re.compile(r"from (\d+\.\d+\.\d+\.\d+)")
ALERT_THRESHOLD = 5


def main() -> None:
    failed_ips = []

    with LOG_FILE.open(encoding="utf-8") as file:
        for line in file:
            if "Failed password" not in line:
                continue

            match = FAILURE_PATTERN.search(line)
            if match:
                failed_ips.append(match.group(1))

    ip_counts = Counter(failed_ips)

    print("=== MINI SIEM REPORT ===")
    for ip, count in ip_counts.items():
        print(f"IP: {ip} | Failed Logins: {count}")
        if count >= ALERT_THRESHOLD:
            print(f"ALERT: Possible brute-force activity from {ip}")


if __name__ == "__main__":
    main()
