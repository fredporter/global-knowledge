#!/usr/bin/env python3
"""Verify research evidence manifests against the files they cite.

Each ``research/*.evidence.json`` manifest pins a file by sha256 and
records checks against it: exact JSON values by key path, or a
markdown title, plus the source, locator, access date and reuse
basis behind the check. This checker proves the pins still match
the corpus, so stale evidence fails loudly instead of graduating
by accident. It replaced the sibling-checkout audit script the
research notes used to point at, which no longer exists on the
hosts; evidence now verifies from this repo alone.

    python3 bin/check_evidence.py
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    manifests = sorted((ROOT / "research").glob("*.evidence.json"))
    problems: list[str] = []
    files = checks = 0
    for manifest in manifests:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        for entry in data.get("files", []):
            files += 1
            rel = entry["path"]
            target = ROOT / rel
            if not target.exists():
                problems.append(f"{manifest.name}: {rel} missing")
                continue
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            if digest != entry.get("sha256"):
                problems.append(f"{manifest.name}: {rel} sha256 stale")
            text = target.read_text(encoding="utf-8", errors="replace")
            if entry.get("uid") and f"uid: {entry['uid']}" not in text:
                problems.append(f"{manifest.name}: {rel} uid mismatch")
            for link in entry.get("links", []):
                if link not in text:
                    problems.append(f"{manifest.name}: {rel} link {link} absent")
            parsed = None
            for check in entry.get("checks", []):
                checks += 1
                source = check.get("source", {})
                for field in ("url", "locator", "accessed", "reuse_basis"):
                    if not source.get(field):
                        problems.append(
                            f"{manifest.name}: {rel} check source lacks {field}")
                if "keys" in check:
                    if parsed is None:
                        parsed = json.loads(text)
                    value = parsed
                    try:
                        for key in check["keys"]:
                            value = value[key]
                    except (KeyError, TypeError):
                        problems.append(
                            f"{manifest.name}: {rel} keys {check['keys']} absent")
                        continue
                    if value != check.get("equals"):
                        problems.append(
                            f"{manifest.name}: {rel} {check['keys']} "
                            f"is {value!r}, evidence says {check.get('equals')!r}")
                elif isinstance(check.get("equals"), str):
                    if f"title: {check['equals']}" not in text:
                        problems.append(
                            f"{manifest.name}: {rel} title is not "
                            f"{check['equals']!r}")
    print(f"evidence: {len(manifests)} manifests, {files} files, "
          f"{checks} checks, problems: {len(problems)}")
    for problem in problems:
        print(" ", problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
