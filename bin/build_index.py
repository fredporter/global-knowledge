#!/usr/bin/env python3
"""Build the deterministic canon index (`_index.json`).

Deterministic by construction: entries are sorted by path and the file contains no
timestamps, so a second run produces an identical byte stream. Run from anywhere:

    python3 bin/build_index.py
    python3 bin/build_index.py --check   # fail if the index is stale

Every entry carries the SHA-256 and byte size of the document it describes. Without
that, the only mark of freshness was a file mtime, which an edit, a restore or a copy
can all preserve — so "the index matches the corpus" was an assumption rather than a
fact. With it, staleness is arithmetic.

Schema 2 adds those two fields. Schema 3 adds ``personal`` per document (``true`` /
``false`` / ``null`` when the flag is missing — ``null`` means denied), so the publish
gate can enforce the privacy contract from the index alone. Nothing reads schema 1
programmatically today: uCore indexes the corpus into its own store, so the file is an
artefact for humans and for the publish gate.
"""
from __future__ import annotations

import argparse
import hashlib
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
INLINE_LIST = re.compile(r"^\[(.*)\]$")
SCHEMA_VERSION = 3



def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _tags(value: str) -> list[str]:
    inline = INLINE_LIST.match(value.strip())
    if inline:
        return [_unquote(item) for item in inline.group(1).split(",") if item.strip()]
    return []


def front_matter(text: str) -> dict[str, object]:
    match = FRONT_MATTER.match(text)
    if not match:
        return {}
    meta: dict[str, object] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.startswith((" ", "\t")):
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        if key == "tags":
            meta["tags"] = _tags(value)
        elif key in {"uid", "title"}:
            meta[key] = _unquote(value)
        elif key == "personal":
            lowered = _unquote(value).lower()
            meta["personal"] = lowered == "true" if lowered in {"true", "false"} else None
    return meta


def build() -> dict[str, object]:
    documents = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in SKIP_TOP:
            continue
        # feed.md is generated from this index (its banner digests this file), so
        # listing it here would make the index its own input and never converge.
        # The publish gate's feed check covers its freshness instead.
        if relative.as_posix() in SKIP_FILES:
            continue
        if relative.as_posix() == "feed.md":
            continue
        raw = path.read_bytes()
        meta = front_matter(raw.decode("utf-8", errors="replace"))
        documents.append(
            {
                "path": relative.as_posix(),
                "uid": str(meta.get("uid", "")),
                "title": str(meta.get("title", "")),
                "tags": list(meta.get("tags", [])),
                "personal": meta.get("personal"),
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
        )
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    return {
        "schema_version": SCHEMA_VERSION,
        "canon_version": version,
        "total_entries": len(documents),
        "documents": documents,
    }


def render(payload: dict[str, object]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the index is stale.")
    args = parser.parse_args()

    payload = build()
    target = ROOT / "_index.json"
    text = render(payload)

    if args.check:
        current = target.read_text(encoding="utf-8") if target.is_file() else ""
        if current != text:
            stale = _describe_drift(current, text)
            print(f"stale: {target.relative_to(ROOT)} {stale}", file=sys.stderr)
            return 1
        print(f"up to date: {target.relative_to(ROOT)} with {payload['total_entries']} entries")
        return 0

    target.write_text(text, encoding="utf-8")
    print(f"wrote {target.relative_to(ROOT)} with {payload['total_entries']} entries")
    return 0


def _describe_drift(current: str, expected: str) -> str:
    """Name what changed, so a failure is actionable rather than just red."""
    try:
        before = json.loads(current) if current else {}
    except json.JSONDecodeError:
        return "(existing index is not valid JSON)"
    after = json.loads(expected)
    old = {entry["path"]: entry for entry in before.get("documents", [])}
    new = {entry["path"]: entry for entry in after.get("documents", [])}
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(
        path for path in set(old) & set(new)
        if "sha256" in new[path]
        and (
            old[path].get("sha256") != new[path].get("sha256")
            or old[path].get("bytes") != new[path].get("bytes")
        )
    )
    parts = []
    if added:
        parts.append(f"{len(added)} added (e.g. {added[0]})")
    if removed:
        parts.append(f"{len(removed)} removed (e.g. {removed[0]})")
    if changed:
        parts.append(f"{len(changed)} changed (e.g. {changed[0]})")
    if not parts:
        totals = (before.get("total_entries"), after.get("total_entries"))
        return f"(totals {totals[0]} -> {totals[1]}, or schema change)"
    return "(" + ", ".join(parts) + ")"


if __name__ == "__main__":
    raise SystemExit(main())
