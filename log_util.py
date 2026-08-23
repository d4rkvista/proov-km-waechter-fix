# log_util.py
# Small helper for writing the nightly fleet log.

import time

LOG_LINES = []
DEBUG = False


def log(message):
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def debug(message):
    if DEBUG:
        log(f"DEBUG: {message}")


def flush_log(path):
    with open(path, "a", encoding="utf-8") as f:
        for line in LOG_LINES:
            f.write(line + "\n")
    LOG_LINES.clear()
