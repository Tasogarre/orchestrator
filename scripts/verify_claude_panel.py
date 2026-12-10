#!/usr/bin/env python3
"""Verify the sealed Claude case packets without starting a model or executing case code."""

import argparse
import hashlib
import json
from pathlib import Path


MANIFEST = Path(__file__).resolve().parents[1] / "docs" / "claude-confirmation.json"


def packet_digest(directory: Path) -> str:
    hashes = {}
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"unexpected symlink in packet: {path.name}")
        if path.is_file():
            key = path.relative_to(directory).as_posix()
            hashes[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    encoded = json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def verify(directory: Path, cases: dict[str, str]) -> None:
    expected = sorted(cases.values())
    found = []
    for path in directory.iterdir():
        if path.is_symlink() or not path.is_dir():
            raise ValueError(f"unexpected packet entry: {path.name}")
        found.append(packet_digest(path))
    if sorted(found) != expected:
        missing = [name for name, digest in cases.items() if digest not in found]
        raise ValueError(f"case packet mismatch; missing or changed: {', '.join(missing)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="private directory containing the nine case folders")
    args = parser.parse_args()
    cases = json.loads(MANIFEST.read_bytes())["cases"]
    try:
        verify(args.directory, cases)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Verified {len(cases)} frozen case packets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
