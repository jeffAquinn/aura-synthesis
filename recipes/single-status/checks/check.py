"""Offline regression check for the single-status recipe."""

import json
import sys
from pathlib import Path


def status(note):
    values = [line[7:].strip(" \t") for line in note.splitlines() if line.startswith("Status:")]
    if len(values) == 1 and values[0] in ("ready", "waiting"):
        return values[0]
    return "invalid"


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Duplicate manifest field")
    return fields


def main():
    if sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 11):
        sys.exit("Requires CPython 3.11.x")
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads(
        (root / "manifest.json").read_text(encoding="utf-8"),
        object_pairs_hook=unique_fields,
    )
    expected = {
        "id": "5ddf7352-1384-41ff-9e8d-6fe1f4a4d7e9",
        "schema": 1,
        "version": "1.0.0",
        "runtime": "CPython 3.11.x",
        "example": "Title: Paper garden\nStatus: ready\n",
    }
    if manifest != expected or type(manifest["schema"]) is not int:
        sys.exit("Unexpected manifest or example")
    example = manifest["example"]
    readme = (root / "README.md").read_text(encoding="utf-8")
    if readme.count("```text\n") != 1 or f"```text\n{example}```\n" not in readme:
        sys.exit("README example differs from manifest")
    cases = [
        (example, "ready"),
        (example.replace("ready", "waiting"), "waiting"),
        ("Title: Paper garden\n", "invalid"),
        (example + "Status: waiting\n", "invalid"),
        (example + "Status: ready\n", "invalid"),
        ("Status:", "invalid"),
        ("Status: unknown", "invalid"),
        ("Status:\t ready \t", "ready"),
        (" Status: ready", "invalid"),
        ("status: ready", "invalid"),
        ("Status: Ready", "invalid"),
    ]
    for number, (note, result) in enumerate(cases, 1):
        if status(note) != result:
            sys.exit(f"Case {number} failed")
    print("PASS single-status 1.0.0")


if __name__ == "__main__":
    main()
