#!/usr/bin/env python3
"""Check the software library for unreasoned unknowns and undocumented entries.

* **Unknowns sweep** — no entry may carry ``version``/``licence`` of ``""``,
  ``"unknown"`` or ``"NOASSERTION"`` unless its ``summary`` states the reason
  (a ``Reason …`` clause).
* **Documentation coverage** — every entry must appear in the generated
  ``tech/software-library.md`` tables (and vice versa). Beyond the tables, an
  entry is *documented* when its id or title is mentioned in curated markdown
  outside the generated tables. Managed-lane kinds and platforms are
  allowlisted (named, never bound / repo docs), so table-only is expected.

    python3 bin/check_software_library.py
    python3 bin/check_software_library.py --unknowns-only
    python3 bin/check_software_library.py --coverage-only
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pack_layout import SOFTWARE_LIBRARY, SOFTWARE_LIBRARY_DOC  # noqa: E402

DATASET = SOFTWARE_LIBRARY
LIBRARY_DOC = SOFTWARE_LIBRARY_DOC
UNKNOWN_VALUES = {"", "unknown", "NOASSERTION"}
ALLOWLISTED_KINDS = {
    "model": "managed lane: named, never bound (table-only by doctrine)",
    "container": "managed lane: named, never bound (table-only by doctrine)",
    "toolchain": "managed lane: owner-managed store, rebuilt from its pin (table-only)",
    "platform": "platform: points at repo/doctrine docs rather than a prose page",
}
TABLE_ID = re.compile(r"^\| `([^`]+)` \|", re.MULTILINE)


def unknowns(entries):
    failures, flagged = [], []
    for entry in entries:
        summary = entry.get("summary", "")
        for field in ("version", "licence"):
            value = entry.get(field, "")
            if value in UNKNOWN_VALUES:
                flagged.append(f"{entry['id']}: {field}={value!r} (reasoned)")
                if "Reason" not in summary:
                    failures.append(f"{entry['id']}: {field}={value!r} with no reason in summary")
    return failures, flagged


def _curated_corpus():
    parts = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in {"bin", ".git", "_site"}:
            continue
        if relative == LIBRARY_DOC.relative_to(ROOT):
            continue
        parts.append(path.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


def coverage(entries):
    failures = []
    text = LIBRARY_DOC.read_text(encoding="utf-8") if LIBRARY_DOC.is_file() else ""
    table_ids = set(TABLE_ID.findall(text))
    entry_ids = {entry["id"] for entry in entries}
    for entry_id in sorted(entry_ids - table_ids):
        failures.append(f"{entry_id}: in dataset but absent from {LIBRARY_DOC.relative_to(ROOT)} tables")
    for entry_id in sorted(table_ids - entry_ids):
        failures.append(f"{entry_id}: in {LIBRARY_DOC.relative_to(ROOT)} tables but absent from dataset")
    corpus = _curated_corpus()

    def mentioned(needle):
        return bool(re.search(rf"(?<![A-Za-z0-9_-]){re.escape(needle)}(?![A-Za-z0-9_-])", corpus))

    buckets = {"documented": [], "allowlisted": [], "undocumented": []}
    for entry in entries:
        if mentioned(entry["id"]) or (entry.get("title") and mentioned(entry["title"])):
            buckets["documented"].append(entry["id"])
        elif entry["kind"] in ALLOWLISTED_KINDS:
            buckets["allowlisted"].append(entry["id"])
        else:
            buckets["undocumented"].append(entry["id"])
            failures.append(f"{entry['id']}: not mentioned outside the generated tables and not allowlisted")
    return failures, buckets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unknowns-only", action="store_true")
    parser.add_argument("--coverage-only", action="store_true")
    args = parser.parse_args()
    entries = json.loads(DATASET.read_text(encoding="utf-8"))["entries"]
    failures = []
    if not args.coverage_only:
        unknown_failures, flagged = unknowns(entries)
        failures += unknown_failures
        print(f"unknowns: {len(flagged)} reasoned unknown(s), {len(unknown_failures)} unreasoned")
        for line in flagged:
            print(f"  {line}")
    if not args.unknowns_only:
        coverage_failures, buckets = coverage(entries)
        failures += coverage_failures
        print(f"coverage: {len(buckets['documented'])} documented, {len(buckets['allowlisted'])} allowlisted, {len(buckets['undocumented'])} undocumented ({len(entries)} entries)")
        for kind, reason in ALLOWLISTED_KINDS.items():
            members = [e["id"] for e in entries if e["kind"] == kind]
            print(f"  allowlisted[{kind}]: {len(members)} - {reason}")
        if buckets["undocumented"]:
            print("  undocumented: " + ", ".join(buckets["undocumented"]))
    if failures:
        print("FAIL:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1
    print("OK: no unreasoned unknowns; every entry is in the generated doc and documented or allowlisted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
