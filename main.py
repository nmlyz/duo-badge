#!/usr/bin/env python3
"""Persist a single growth proposal line."""

from pathlib import Path
import os

PROPOSAL = (
    "Make the weekly badge a two-person badge that mints only after you "
    "and one invited profile both check in on three of the same days, so "
    "every mint brings in a partner who has to keep returning to finish it."
)
MAX_CHARS = 280


def render_proposal():
    if not PROPOSAL or len(PROPOSAL) > MAX_CHARS:
        raise ValueError("proposal length is not allowed")
    if PROPOSAL.count(".") != 1 or not PROPOSAL.endswith("."):
        raise ValueError("proposal must be one sentence")
    if PROPOSAL.strip() != PROPOSAL:
        raise ValueError("proposal has surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in PROPOSAL):
        raise ValueError("proposal contains a control character")
    return PROPOSAL.encode("utf-8") + b"\n"


def target_path():
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder).expanduser() / "entry.txt"


def store(payload):
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_name(destination.name + ".staging")
    with staging.open("wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(staging, 0o644)
    staging.replace(destination)
    if destination.read_bytes() != payload:
        raise OSError("stored proposal failed verification")


def run():
    store(render_proposal())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
