import csv
from datetime import datetime
import hashlib
import os
import re
import psutil

#don't forget to 'pip install psutil'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_FOLDER = os.path.join(BASE_DIR, "monitored_files")
BASELINE_CSV = os.path.join(BASE_DIR, "baseline_hashes.csv")
ALERT_LOG = os.path.join(BASE_DIR, "security_alerts.log")

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
]

MAX_OUTBOUND_CONNECTIONS = 15


def log_alert(category, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] [{category}] {message}"
    print(entry)
    with open(ALERT_LOG, mode="a", encoding="utf-8") as log_file:
        log_file.write(entry + "\n")


def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()


def check_file_integrity():
    if not os.path.exists(BASELINE_CSV):
        log_alert("SYSTEM_ERROR", "Baseline CSV missing. Run createbase.py first.")
        return

    baseline = {}
    with open(BASELINE_CSV, mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            baseline[row["File Name"]] = row["SHA-256 Hash"]

    current_files = {}
    for filename in os.listdir(TARGET_FOLDER):
        filepath = os.path.join(TARGET_FOLDER, filename)
        if os.path.isfile(filepath):
            current_files[filename] = calculate_sha256(filepath)

    for filename, old_hash in baseline.items():
        if filename not in current_files:
            log_alert("INTEGRITY_DELETED", f"File deleted: {filename}")
        elif current_files[filename] != old_hash:
            log_alert("INTEGRITY_MODIFIED", f"Unauthorized change detected in: {filename}")

    for filename in current_files:
        if filename not in baseline:
            log_alert("INTEGRITY_NEW_FILE", f"Unapproved file added: {filename}")


def scan_signatures():
    for filename in os.listdir(TARGET_FOLDER):
        filepath = os.path.join(TARGET_FOLDER, filename)
        if os.path.isfile(filepath):
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            for pattern in SIGNATURES:
                if re.search(pattern, content):
                    log_alert("SIGNATURE_MATCH", f"Suspicious pattern '{pattern}' found in {filename}")


def monitor_network():
    outbound = []
    for conn in psutil.net_connections(kind="inet"):
        if conn.status == "ESTABLISHED" and conn.raddr:
            outbound.append(conn)

    total_outbound = len(outbound)
    print(f"Active outbound connections: {total_outbound}")

    if total_outbound > MAX_OUTBOUND_CONNECTIONS:
        log_alert(
            "NETWORK_ANOMALY",
            f"Excessive outbound connections detected ({total_outbound} active, threshold is {MAX_OUTBOUND_CONNECTIONS})",
        )


def run_layered_defense():
    print("=== Starting Layered Defence Scan ===")
    check_file_integrity()
    scan_signatures()
    monitor_network()
    print("=== Scan Complete. Check security_alerts.log for incident records. ===")


if __name__ == "__main__":
    run_layered_defense()
