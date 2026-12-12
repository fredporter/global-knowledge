#!/usr/bin/env python3
"""Give canon documents the front matter the lint expects.

Fourteen documents were missing ``title`` and ``tags``. That is hygiene rather than
doctrine, so the lint reports it as a warning and work continues — but an untitled
document is also an unindexed-in-practice document: `_index.json` records an empty title,
search shows a filename, and the reader has no heading to trust.

The rule this script follows is narrow and repeatable: **fill only what is missing**,
never rewrite what an author wrote. A title comes from the document's own first heading;
tags come from where the document lives plus its filename. The fill set also includes the
privacy flag ``personal: false`` (deny-by-default — see the layering spec). Documents a
generator owns (``generated: true``) and ``feed.md`` are never touched here: their
generators emit the flag. Run ``--check`` to see what would change.

    python3 bin/normalise_front_matter.py --check
    python3 bin/normalise_front_matter.py
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_TOP = {"bin", ".git", "_site"}
FRONT_MATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)

#: Owned by bin/generate_feed.py; its banner carries the privacy flag (see S5).
SKIP_PATHS = {"feed.md"}

#: Directory to tag, so a document inherits the vocabulary of where it lives.
AREA_TAGS = {
    "standards": "standard",
    "research": "research",
    "tech": "tech",
    "learn": "learn",
    "skills": "skill",
}


def first_heading(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def topic_tag(path: Path) -> str:
    stem = path.stem
    stem = re.sub(r"[-_]+", "-", stem).strip("-").lower()
    # Dated process documents keep their date out of the tag.
    return re.sub(r"-\d{4}-\d{2}-\d{2}$", "", stem)


def derived_title(path: Path, text: str) -> str:
    heading = first_heading(text)
    if heading:
        return heading
    return path.stem.replace("-", " ").replace("_", " ").strip().title()


def derived_tags(path: Path) -> list[str]:
    relative = path.relative_to(ROOT)
    tags = ["knowledge"]
    area = AREA_TAGS.get(relative.parts[0]) if len(relative.parts) > 1 else ""
    if area:
        tags.append(area)
    tags.append(topic_tag(path))
    seen: list[str] = []
    for tag in tags:
        if tag and tag not in seen:
            seen.append(tag)
    return seen


def normalise(path: Path) -> tuple[str, list[str]]:
    """Return (new_text, list of added keys) for one document."""
    text = path.read_text(encoding="utf-8", errors="replace")
    match = FRONT_MATTER.match(text)
    added: list[str] = []

    if not match:
        block = (
            "---\n"
            f"title: {derived_title(path, text)}\n"
            f"tags: [{', '.join(derived_tags(path))}]\n"
            "personal: false\n"
            "---\n"
        )
        return block + text, ["title", "tags", "personal"]

    body = match.group(1)
    lines = body.splitlines()
    # A key with an empty value is missing: the lint asks whether the field carries a
    # value, so ``tags:`` on its own must be filled rather than treated as present.
    present = set()
    for line in lines:
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        if value.strip():
            present.add(key.strip())
    if "title" not in present:
        lines.append(f"title: {derived_title(path, text)}")
        added.append("title")
    if "tags" not in present:
        lines.append(f"tags: [{', '.join(derived_tags(path))}]")
        added.append("tags")
    if "personal" not in present:
        # An existing empty ``personal:`` is a missing flag, not a declaration:
        # reuse that line rather than appending a duplicate key.
        for index, line in enumerate(lines):
            if line.partition(":")[0].strip() == "personal":
                lines[index] = "personal: false"
                break
        else:
            lines.append("personal: false")
        added.append("personal")
    if not added:
        return text, []

    rebuilt = "---\n" + "\n".join(lines) + "\n---\n"
    return rebuilt + text[match.end():], added


def documents() -> list[Path]:
    found = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in SKIP_TOP or relative.as_posix() in SKIP_PATHS:
            continue
        # Generator-owned: the banner is the source of truth, never hand-fill it.
        text = path.read_text(encoding="utf-8", errors="replace")
        match = FRONT_MATTER.match(text)
        if match and any(
            line.partition(":")[0].strip() == "generated"
            and line.partition(":")[2].strip().lower() == "true"
            for line in match.group(1).splitlines()
            if ":" in line and not line.startswith((" ", "\t"))
        ):
            continue
        found.append(path)
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report without writing.")
    args = parser.parse_args()

    changed = 0
    for path in documents():
        text, added = normalise(path)
        if not added:
            continue
        changed += 1
        relative = path.relative_to(ROOT).as_posix()
        print(f"  {'would add' if args.check else 'added'} {', '.join(added)} → {relative}")
        if not args.check:
            path.write_text(text, encoding="utf-8")

    verb = "would change" if args.check else "changed"
    print(f"{verb} {changed} document(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
