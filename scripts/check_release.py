"""Verify release-level pins for the source manifest and compiled paper."""

from __future__ import annotations

import hashlib
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent.parent
CHECKSUMS = ROOT / "RELEASE_SHA256.txt"
REQUIRED = {
    "MANIFEST_SHA256.txt",
    "paper/Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2.pdf",
}


def main() -> None:
    seen: set[str] = set()
    failures: list[str] = []
    for number, raw in enumerate(CHECKSUMS.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            expected, relative = line.split(None, 1)
        except ValueError:
            failures.append(f"line {number}: malformed")
            continue
        posix = PurePosixPath(relative)
        if posix.is_absolute() or ".." in posix.parts or relative in seen:
            failures.append(f"line {number}: unsafe or duplicate path {relative}")
            continue
        seen.add(relative)
        path = ROOT.joinpath(*posix.parts)
        if not path.is_file():
            failures.append(f"missing {relative}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest().upper()
        if actual != expected.upper():
            failures.append(f"mismatch {relative}")
    if seen != REQUIRED:
        failures.append(
            f"release paths differ: expected={sorted(REQUIRED)} actual={sorted(seen)}"
        )
    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        raise SystemExit(1)
    print("PASS release checksums 2/2")


if __name__ == "__main__":
    main()
