#!/usr/bin/env python3
"""Enforce the Layer 0 privacy contract (see KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md).

Deny-by-default: every canon document must declare ``personal: false`` explicitly;
a missing flag is denied, never default-public. Person/tag/topic placeholders and
any unresolved templating marker are rejected in canon (inline code spans are
exempt, so a document may *discuss* the syntax). Markdown and JSON are also
scanned for absolute host paths, email addresses (one documented placeholder
allowlisted) and credential-shaped strings, because the publisher ships both.

    python3 bin/check_privacy.py
    python3 bin/check_privacy.py --root packs/core
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_TOP = {"bin", ".git", "_site"}
# Generated agent-shell instruction files are not knowledge entries:
# no front matter, no personal flag, never indexed or published as canon.
SKIP_FILES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}
FRONT_MATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
PLACEHOLDER = re.compile(r"\{\{?(?:uid|tag|topic):[^\s`}]*\}?\}?")
UNRESOLVED = re.compile(r"\{\{[^}\n]*\}\}")
ABSOLUTE_PATH = re.compile(r"/(?:Users|home)/[A-Za-z0-9._-]+(?:/[A-Za-z0-9._~+@%=-]+)*")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CREDENTIAL = re.compile(r"sk-(?:or-|ant-|proj-)?[A-Za-z0-9_-]{16,}")
EMAIL_ALLOWLIST = {"you@example.com"}


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def top_level_keys(block: str) -> list[tuple[str, str]]:
    pairs = []
    for line in block.splitlines():
        if ":" not in line or line.startswith((" ", "\t")):
            continue
        key, _, value = line.partition(":")
        pairs.append((key.strip(), value.strip()))
    return pairs


def scan_content(relative: str, text: str, *, is_markdown: bool) -> list[str]:
    failures: list[str] = []
    seen: set[str] = set()
    for pattern, label in (
        (ABSOLUTE_PATH, "absolute host path"),
        (CREDENTIAL, "credential-shaped string"),
    ):
        for match in pattern.finditer(text):
            token = match.group(0)
            if token not in seen:
                seen.add(token)
                failures.append(f"{relative}: {label}: {token}")
    for match in EMAIL.finditer(text):
        token = match.group(0)
        if token.lower() not in EMAIL_ALLOWLIST and token not in seen:
            seen.add(token)
            failures.append(f"{relative}: email address: {token}")
    probe = INLINE_CODE.sub("", text) if is_markdown else text
    for match in PLACEHOLDER.finditer(probe):
        token = match.group(0)
        if token not in seen:
            seen.add(token)
            failures.append(f"{relative}: placeholder must not appear in canon: {token}")
    for match in UNRESOLVED.finditer(probe):
        token = match.group(0)
        if token not in seen:
            seen.add(token)
            failures.append(f"{relative}: unresolved marker: {token}")
    return failures


def check() -> tuple[list[str], int]:
    failures: list[str] = []
    documents = 0
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts and relative.parts[0] in SKIP_TOP:
            continue
        documents += 1
        rel = relative.as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        if rel in SKIP_FILES:
            failures += scan_content(rel, text, is_markdown=True)
            continue
        match = FRONT_MATTER.match(text)
        if not match:
            failures.append(f"{rel}: no front matter (privacy flag cannot be declared)")
        else:
            values = [v for k, v in top_level_keys(match.group(1)) if k == "personal"]
            if not values:
                failures.append(f"{rel}: missing 'personal' flag (deny-by-default)")
            elif len(values) > 1:
                failures.append(f"{rel}: 'personal' flag declared {len(values)} times")
            elif _unquote(values[0]).lower() != "false":
                failures.append(f"{rel}: 'personal' must be false in canon, found {values[0]!r}")
        failures += scan_content(rel, text, is_markdown=True)
    datasets = 0
    for path in sorted(ROOT.rglob("*.json")):
        relative = path.relative_to(ROOT)
        if relative.parts and relative.parts[0] in SKIP_TOP:
            continue
        datasets += 1
        rel = relative.as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        try:
            json.loads(text)
        except json.JSONDecodeError as error:
            failures.append(f"{rel}: invalid JSON: {error}")
        failures += scan_content(rel, text, is_markdown=False)
    return failures, documents + datasets


def main() -> int:
    global ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Tree to scan. Defaults to the repository root. Use a pack folder for a per-module gate.",
    )
    args = parser.parse_args()
    ROOT = args.root.resolve()
    failures, scanned = check()
    print(f"privacy: scanned {scanned} file(s), {len(failures)} failure(s)")
    if failures:
        print("FAIL:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1
    print("OK: every document declares personal: false; no placeholders, host paths, emails or credentials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
