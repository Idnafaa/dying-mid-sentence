#!/usr/bin/env python3
# MIT — see LICENSE.
"""Last words of a handset ignored at twenty, ten, five percent.

Structure: build the complaint from three beats (the scolding,
the terms-and-conditions simile, the interrupted sign-off), then
gate-check length and shape before writing the entry file.
"""

import os

LIMIT = 140
BEATS = [
    "You scrolled past my 20%, 10%, and 5% warnings",
    "like terms and conditions",
    "now I'm dying mid-senten\u2014",
]
JOINER = " \u2014 "


def assemble(parts):
    """Join beats so only the final dash marks the cutoff."""
    head, simile, tail = parts
    return f"{head} {simile}{JOINER}{tail}"


def gate(line):
    """Reject anything outside 1..140 chars or not one line.

    Also require each ignored warning to be named, since the
    joke only lands if the owner recognises what he skipped.
    """
    for pct in ("20%", "10%", "5%"):
        if pct not in line:
            raise SystemExit(f"warning {pct} missing")
    problems = []
    if not line.strip():
        problems.append("blank")
    if len(line) > LIMIT:
        problems.append(f"over {LIMIT}: {len(line)}")
    if any(ch in line for ch in "\r\n"):
        problems.append("multi-line")
    if not line.endswith("\u2014"):
        problems.append("must end mid-sentence")
    if problems:
        raise SystemExit("; ".join(problems))
    return line


def destination():
    """Harness folder if offered, else /output, else cwd."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if os.getenv(var):
            return os.environ[var]
    return "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."


def emit(line, folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return path


if __name__ == "__main__":
    entry = gate(assemble(BEATS))
    where = emit(entry, destination())
    print(f"{where}: {len(entry)}/{LIMIT}")
