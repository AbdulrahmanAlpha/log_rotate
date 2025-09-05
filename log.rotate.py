#!/usr/bin/env python3
"""
Log Rotation & Compression Script
---------------------------------

📌 What this script does:
1. Rotates logs → renames the current log with a timestamp.
2. Compresses the rotated log file into `.gz` format.
3. Moves compressed logs into an archive directory.
4. (Optional) Can later be extended to upload archives to S3.

✅ DevOps Use Case:
Helps prevent disk space issues by managing log growth.
Useful for apps like Nginx, Jenkins, or custom microservices.

Author: Abdulrahman A. Muhamad
"""

import os
import shutil
import gzip
from datetime import datetime

# === CONFIGURATION ===
LOG_DIR = "/var/log/myapp"          # Directory where logs are stored
ARCHIVE_DIR = "/var/log/myapp/archive"  # Where compressed logs will be kept
LOG_FILE = "app.log"                # Main log file name


def rotate_log():
    """
    Rotate the log file:
    - Rename app.log → app-YYYYMMDD_HHMMSS.log
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    old_log = os.path.join(LOG_DIR, LOG_FILE)
    rotated_log = os.path.join(LOG_DIR, f"app-{timestamp}.log")

    if os.path.exists(old_log):
        os.rename(old_log, rotated_log)
        print(f"[✔] Rotated log: {old_log} → {rotated_log}")
        return rotated_log
    else:
        print("[!] No log file to rotate.")
        return None


def compress_log(file_path):
    """
    Compress the rotated log file into .gz format
    """
    if not file_path:
        return None

    compressed_path = f"{file_path}.gz"
    with open(file_path, "rb") as f_in, gzip.open(compressed_path, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)

    os.remove(file_path)  # remove original uncompressed log
    print(f"[✔] Compressed log: {compressed_path}")
    return compressed_path


def archive_log(file_path):
    """
    Move compressed log to archive directory
    """
    if not file_path:
        return

    os.makedirs(ARCHIVE_DIR, exist_ok=True)
    dest_path = os.path.join(ARCHIVE_DIR, os.path.basename(file_path))
    shutil.move(file_path, dest_path)
    print(f"[✔] Archived log: {dest_path}")


if __name__ == "__main__":
    rotated = rotate_log()
    compressed = compress_log(rotated)
    archive_log(compressed)
    print("[🎯] Log rotation, compression, and archiving complete.")
