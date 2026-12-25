# SPDX-License-Identifier: MIT
"""Write one funny, eerily plausible prediction about daily life in 2030.

The line is fixed and deterministic: no input, randomness, network, or
clock is involved, so every run writes exactly the same bytes.
"""

import os
import tempfile
from pathlib import Path

# Winner of the blind internal tournament in TOURNAMENT.md, revised
# afterwards: "subtitle" as a verb replaces the transcribe/offer pair,
# and "charge extra to reveal how they end" lands the subscription
# punchline in fewer words than the original premium-package phrasing.
LINE = (
    "In 2030, my apartment walls will subtitle the neighbors' arguments, "
    "then charge extra to reveal how they end."
)
MAX_CHARS = 180


def output_dir() -> Path:
    """First set of $MAKEFUN_OUTPUT_DIR, $ENTRY_OUTPUT, else /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def check(line: str) -> None:
    """Self-gate mirroring the bounty gate: one line, 1-180 characters."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    check(LINE)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(LINE.encode("utf-8") + b"\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, directory / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise
    # Make the rename itself durable where the platform supports it.
    try:
        dir_fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return 0
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
