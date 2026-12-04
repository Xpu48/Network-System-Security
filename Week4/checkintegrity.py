import csv
from datetime import datetime
import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_FOLDER = os.path.join(BASE_DIR, "monitored_files")
BASELINE_CSV = os.path.join(BASE_DIR, "baseline_hashes.csv")
EXECUTABLE_EXTS = (".exe", ".py", ".bat", ".sh", ".dll")


def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()

    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest()


def verify_integrity():
    if not os.path.exists(BASELINE_CSV):
        print(f"Error: Baseline file '{BASELINE_CSV}' not found.")
        return

    baseline = {}
    with open(BASELINE_CSV, mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            baseline[row["File Name"]] = {
                "hash": row["SHA-256 Hash"],
                "timestamp": row["Timestamp"],
            }

    current_files = {}
    for filename in os.listdir(TARGET_FOLDER):
        filepath = os.path.join(TARGET_FOLDER, filename)
        if os.path.isfile(filepath):
            current_files[filename] = calculate_sha256(filepath)

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"--- Integrity Scan Results ({scan_time}) ---")

    for filename, data in baseline.items():
        if filename not in current_files:
            print(f"[DELETED]  {filename} (Baseline recorded: {data['timestamp']})")
        elif current_files[filename] != data["hash"]:
            alert = " [HIGH RISK: Executable/Script Modified]" if filename.lower().endswith(EXECUTABLE_EXTS) else ""
            print(f"[MODIFIED] {filename}{alert}")
        else:
            print(f"[OK]       {filename}")

    for filename in current_files:
        if filename not in baseline:
            alert = " [HIGH RISK: Unknown Executable/Script]" if filename.lower().endswith(EXECUTABLE_EXTS) else ""
            print(f"[NEW FILE] {filename}{alert}")


if __name__ == "__main__":
    verify_integrity()
