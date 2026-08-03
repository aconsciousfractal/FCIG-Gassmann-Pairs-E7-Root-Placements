"""Fail-closed, cross-platform verifier for MANIFEST_SHA256.txt."""

from __future__ import annotations

import hashlib
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "MANIFEST_SHA256.txt"
CONTROL_FILES = {"MANIFEST_SHA256.txt", "RELEASE_SHA256.txt"}
RELEASE_PDF = (
    "paper/Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2.pdf"
)
IGNORED_DIRS = {".git", ".venv", "__pycache__", "results"}
IGNORED_SUFFIXES = {
    ".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".log", ".out",
    ".pyc", ".synctex.gz", ".toc",
}


def is_ignored(relative: str) -> bool:
    posix = PurePosixPath(relative)
    if relative in CONTROL_FILES or relative == RELEASE_PDF:
        return True
    if any(part in IGNORED_DIRS for part in posix.parts):
        return True
    return any(relative.endswith(suffix) for suffix in IGNORED_SUFFIXES)


def discover_required_paths() -> set[str]:
    return {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file()
        and not is_ignored(path.relative_to(ROOT).as_posix())
    }


def main() -> None:
    seen: set[str] = set()
    failures: list[str] = []
    for number, raw in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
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

    required = discover_required_paths()
    if seen != required:
        for relative in sorted(required - seen):
            failures.append(f"unlisted distributed file {relative}")
        for relative in sorted(seen - required):
            failures.append(f"unexpected manifest path {relative}")

    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        raise SystemExit(1)
    print(f"PASS manifest {len(seen)}/{len(required)} (complete public source surface)")


if __name__ == "__main__":
    main()
