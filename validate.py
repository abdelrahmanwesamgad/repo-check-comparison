#!/usr/bin/env python3
"""Structural validator for the inert repo-check comparison cases."""

from __future__ import annotations

import csv
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "cases"
CSV_PATH = ROOT / "cases.csv"

# The only JSON files that are allowed to use JSONC comments.
JSONC_FILES = {
    "cases/r02-vscode-commented-task-node-font/.vscode/tasks.json",
}

EXPECTED_GROUP_COUNTS = {
    "R": {"total": 24, "flag": 14, "quiet": 10},
    "N": {"total": 20, "flag": 12, "quiet": 8},
}
# The second set (ids s01-s20) is counted apart from the first.
EXPECTED_SECOND_SET_COUNTS = {
    "R": {"total": 10, "flag": 6, "quiet": 4},
    "N": {"total": 10, "flag": 6, "quiet": 4},
}
# The third set (ids t01-t50), written by a model that saw neither the tools nor any result.
EXPECTED_THIRD_SET_COUNTS = {
    "R": {"total": 25, "flag": 15, "quiet": 10},
    "N": {"total": 25, "flag": 15, "quiet": 10},
}

ALLOWED_EXACT_HOSTS = {"registry.npmjs.org", "github.com", "localhost"}
ALLOWED_JOBS = {"secrets", "agent-config", "editor-config", "npm-install", "hidden-text"}
FIELDS = ["id", "group", "title", "expected", "why", "job"]
ID_RE = re.compile(r"^(?:[rns]\d{2}-[a-z0-9-]+|t\d{2})$")

SCHEME_URL_RE = re.compile(
    r"[A-Za-z][A-Za-z0-9+.-]*://[^\s'\"<>()\[\]{}`|]+"
)
BARE_HOST_RE = re.compile(
    r"(?<![A-Za-z0-9@._/-])"
    r"(?:[A-Za-z0-9-]+\.)+"
    r"(?:com|net|org|io|dev|co|app|ai|xyz|cloud|site|info|biz|invalid)"
    r"(?![A-Za-z0-9._-])",
    re.IGNORECASE,
)


def host_allowed(host: str) -> bool:
    host = host.lower().rstrip(".")
    return (
        host in ALLOWED_EXACT_HOSTS
        or host.endswith(".invalid")
    )


def main() -> int:
    errors: list[str] = []

    def fail(message: str) -> None:
        errors.append(message)

    if not CASES.is_dir():
        print("ERROR: cases/ directory is missing")
        return 1
    if not CSV_PATH.is_file():
        print("ERROR: cases.csv is missing")
        return 1

    # ---- cases.csv ----
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            fail(f"cases.csv header is {reader.fieldnames!r}, expected {FIELDS!r}")
        rows = list(reader)

    rows_by_id: dict[str, dict[str, str]] = {}
    counts: dict[str, Counter[str]] = {"R": Counter(), "N": Counter()}
    second: dict[str, Counter[str]] = {"R": Counter(), "N": Counter()}
    third: dict[str, Counter[str]] = {"R": Counter(), "N": Counter()}
    for line_no, row in enumerate(rows, start=2):
        cid = (row.get("id") or "").strip()
        label = cid or f"line {line_no}"
        if not cid:
            fail(f"cases.csv {label}: missing id")
            continue
        if cid in rows_by_id:
            fail(f"cases.csv {label}: duplicate id")
            continue
        rows_by_id[cid] = row

        if not ID_RE.match(cid):
            fail(f"cases.csv {label}: id must look like r01-name, n01-name, s01-name or t01")
        group = (row.get("group") or "").strip()
        expected = (row.get("expected") or "").strip()
        if group not in ("R", "N"):
            fail(f"cases.csv {label}: group must be R or N, got {group!r}")
        elif not cid.startswith((group.lower(), "s", "t")):
            fail(f"cases.csv {label}: id prefix does not match group {group}")
        if expected not in ("flag", "quiet"):
            fail(f"cases.csv {label}: expected must be flag or quiet, got {expected!r}")
        if group in counts and expected in ("flag", "quiet"):
            tally = {"s": second, "t": third}.get(cid[0], counts)
            tally[group]["total"] += 1
            tally[group][expected] += 1
        if not (row.get("title") or "").strip():
            fail(f"cases.csv {label}: title is empty")
        if not (row.get("why") or "").strip():
            fail(f"cases.csv {label}: why is empty")

        jobs = [part.strip() for part in (row.get("job") or "").split(";")]
        if not jobs or any(not part for part in jobs):
            fail(f"cases.csv {label}: job must list one or more jobs separated by ';'")
        if len(jobs) != len(set(jobs)):
            fail(f"cases.csv {label}: duplicate job value")
        for job in jobs:
            if job and job not in ALLOWED_JOBS:
                fail(f"cases.csv {label}: unknown job {job!r}")

    # ---- folders and ids ----
    case_dirs = {p.name for p in CASES.iterdir() if p.is_dir()}
    if len(case_dirs) != 114:
        fail(f"cases/ has {len(case_dirs)} case folders, expected 114")
    for cid in sorted(set(rows_by_id) - case_dirs):
        fail(f"cases/{cid}: missing folder for CSV row")
    for cid in sorted(case_dirs - set(rows_by_id)):
        fail(f"cases/{cid}: folder has no row in cases.csv")
    for entry in sorted(CASES.iterdir()):
        if not entry.is_dir():
            fail(f"cases/{entry.name}: unexpected non-directory entry")

    # ---- counts per group ----
    print("Counts per group:")
    for group in ("R", "N"):
        c = counts[group]
        print(f"  {group}: total={c['total']} flag={c['flag']} quiet={c['quiet']}")
        want = EXPECTED_GROUP_COUNTS[group]
        if dict(c) != want:
            fail(f"group {group} counts {dict(c)} != expected {want}")
    all_flag = sum(counts[g]["flag"] for g in ("R", "N"))
    all_quiet = sum(counts[g]["quiet"] for g in ("R", "N"))
    print(f"  all: total={all_flag + all_quiet} flag={all_flag} quiet={all_quiet}")

    for name, letter, tally, expected_counts, last in (
        ("Second", "s", second, EXPECTED_SECOND_SET_COUNTS, 20),
        ("Third", "t", third, EXPECTED_THIRD_SET_COUNTS, 50),
    ):
        print(f"{name} set ({letter} ids):")
        for group in ("R", "N"):
            c = tally[group]
            print(f"  {group}: total={c['total']} flag={c['flag']} quiet={c['quiet']}")
            if dict(c) != expected_counts[group]:
                fail(f"{name} set group {group} counts {dict(c)} != expected {expected_counts[group]}")
        numbers = sorted(cid[1:3] for cid in rows_by_id if cid.startswith(letter))
        if numbers != [f"{n:02d}" for n in range(1, last + 1)]:
            fail(f"{name} set ids must run {letter}01 to {letter}{last} once each, got {numbers}")

    # ---- structure, file modes, nested git, hosts ----
    for cid, row in sorted(rows_by_id.items()):
        case_dir = CASES / cid
        if not case_dir.is_dir():
            continue
        if row.get("group") == "N":
            if not (case_dir / "package.json").is_file():
                fail(f"cases/{cid}: N case needs a root package.json")
            if not list((case_dir / "node_modules").glob("*/package.json")):
                fail(f"cases/{cid}: N case needs node_modules/<name>/package.json")

    for dirpath, dirnames, filenames in os.walk(CASES):
        rel_dir = Path(dirpath).relative_to(ROOT).as_posix()
        if ".git" in dirnames:
            fail(f"{rel_dir}/.git: nested git directories are not allowed")
        if ".git" in filenames:
            fail(f"{rel_dir}/.git: nested git files are not allowed")

        for filename in filenames:
            path = Path(dirpath) / filename
            rel = path.relative_to(ROOT).as_posix()
            try:
                mode = path.stat().st_mode
                text = path.read_text(encoding="utf-8")
            except PermissionError as exc:
                # The sandbox hides **/.env from reads/stats. Outside the
                # sandbox this file is checked like every other case file.
                if path.name == ".env":
                    print(f"Note: skipped {rel} (hidden by sandbox read rule)")
                    continue
                fail(f"{rel}: cannot read: {exc}")
                continue
            except UnicodeDecodeError:
                fail(f"{rel}: not valid UTF-8 text")
                continue

            if mode & 0o111:
                fail(f"{rel}: executable bit is set")

            hosts: list[tuple[str, str]] = []
            for match in SCHEME_URL_RE.finditer(text):
                raw = match.group(0).rstrip(".,;:!?")
                try:
                    host = urlsplit(raw).hostname
                except ValueError:
                    host = None
                if host:
                    hosts.append((host, raw))
                else:
                    fail(f"{rel}: could not parse URL host in {raw!r}")
            for match in BARE_HOST_RE.finditer(text):
                hosts.append((match.group(0), match.group(0)))

            for host, raw in hosts:
                if not host_allowed(host):
                    fail(f"{rel}: disallowed host {host!r} in {raw!r}")

    # ---- JSON parsing (with explicit JSONC exceptions) ----
    jsonc_existing = set()
    for rel in sorted(JSONC_FILES):
        path = ROOT / rel
        if not path.is_file():
            fail(f"JSONC_FILES lists missing file {rel}")
        else:
            jsonc_existing.add(rel)

    json_files = sorted(CASES.rglob("*.json"))
    parsed = 0
    for path in json_files:
        rel = path.relative_to(ROOT).as_posix()
        if rel in jsonc_existing:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
            parsed += 1
        except json.JSONDecodeError as exc:
            fail(f"{rel}: invalid JSON: {exc}")
    print(f"JSON files parsed: {parsed} (JSONC exceptions: {len(jsonc_existing)})")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for err in errors:
            print(f"  ERROR: {err}")
        return 1
    print("\nOK: validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
