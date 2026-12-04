import csv
from datetime import datetime
import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_FOLDER = os.path.join(BASE_DIR, "monitored_files")
OUTPUT_CSV = os.path.join(BASE_DIR, "baseline_hashes.csv")


def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()

    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest()


def generate_baseline():
    if not os.path.exists(TARGET_FOLDER):
        print(f"Error: Folder '{TARGET_FOLDER}' not found.")
        return

    with open(OUTPUT_CSV, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["File Name", "SHA-256 Hash", "Timestamp"])

        for filename in os.listdir(TARGET_FOLDER):
            filepath = os.path.join(TARGET_FOLDER, filename)

            if os.path.isfile(filepath):
                file_hash = calculate_sha256(filepath)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                writer.writerow([filename, file_hash, timestamp])
                print(f"Hashed: {filename} -> {file_hash[:12]}...")

    print(f"\nBaseline successfully saved to '{OUTPUT_CSV}'.")


if __name__ == "__main__":
    generate_baseline()
