#!/usr/bin/env python3
"""One-shot link repair after ``git mv`` into packs/.

Resolves each relative markdown link from the pre-move path, maps the target
through the rename table, then:

* same pack or collection file: rewrite the relative path;
* cross-pack: replace the filesystem link with an optional wiki reference
  (UID when the target has one, otherwise the pack-relative path).

Does not rewrite fenced examples. Safe to inspect with ``--dry-run``.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

from pack_layout import ROOT, pack_of

MD_LINK = re.compile(r"(!?\[[^\]]*\]\()([^)]+)(\))")
FENCE = re.compile(r"(```.*?```)", re.DOTALL)
UID = re.compile(r"^uid:\s*(.+)$", re.MULTILINE)
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#")


def rename_map() -> dict[str, str]:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "diff", "--cached", "--find-renames", "--name-status"],
        capture_output=True,
        text=True,
        check=False,
    )
    mapping: dict[str, str] = {}
    for line in result.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[0].startswith("R"):
            mapping[parts[1]] = parts[2]
        elif len(parts) == 2 and parts[0] in {"M", "A", "D"}:
            continue
    # Unmoved tracked files keep their path.
    listed = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files"],
        capture_output=True,
        text=True,
        check=True,
    )
    moved_new = set(mapping.values())
    for path in listed.stdout.splitlines():
        if path not in mapping and path not in moved_new:
            mapping[path] = path
    return mapping


def invert(mapping: dict[str, str]) -> dict[str, str]:
    inverse = {}
    for old, new in mapping.items():
        inverse[new] = old
    return inverse


def map_target(old_target: Path, mapping: dict[str, str]) -> Path | None:
    try:
        relative = old_target.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return None
    if relative in mapping:
        return ROOT / mapping[relative]
    # Directory target: rewrite using the first mapped child prefix.
    prefix = relative.rstrip("/") + "/"
    matches = [new for old, new in mapping.items() if old.startswith(prefix)]
    if matches:
        # Common new parent of mapped children, minus the unmatched tail.
        old_dir = relative.rstrip("/")
        new_candidates = []
        for old, new in mapping.items():
            if old == old_dir or old.startswith(prefix):
                suffix = old[len(old_dir) :].lstrip("/")
                new_dir = new[: len(new) - len(suffix)].rstrip("/") if suffix else new
                new_candidates.append(new_dir)
        if new_candidates:
            return ROOT / sorted(set(new_candidates))[0]
    # Directory that still exists at the old location (collection docs).
    if (ROOT / relative).exists():
        return ROOT / relative
    return None


def target_uid(path: Path) -> str:
    if not path.is_file() or path.suffix != ".md":
        return ""
    match = UID.search(path.read_text(encoding="utf-8", errors="replace"))
    return match.group(1).strip().strip("\"'") if match else ""


def wiki_for(new_target: Path, label: str) -> str:
    uid = target_uid(new_target)
    if uid:
        return f"[[{uid}|{label}]]"
    relative = new_target.relative_to(ROOT).as_posix()
    if relative.endswith(".md"):
        relative = relative[:-3]
    return f"[[{relative}|{label}]]"


def split_target(raw: str) -> tuple[str, str, str]:
    stripped = raw.strip()
    extra = ""
    if " " in stripped and not stripped.startswith("<"):
        path, _, rest = stripped.partition(" ")
        extra = " " + rest
    else:
        path = stripped
    path = path.strip("<>")
    file_part, hash_, fragment = path.partition("#")
    fragment = hash_ + fragment if hash_ else ""
    return file_part, fragment, extra


def rewrite_file(
    current: Path,
    old_relative: str,
    mapping: dict[str, str],
    dry_run: bool,
) -> tuple[int, int]:
    text = current.read_text(encoding="utf-8")
    old_parent = (ROOT / old_relative).parent
    current_pack = pack_of(current.relative_to(ROOT).as_posix())
    changed_same = 0
    changed_cross = 0

    def replace_segment(segment: str) -> str:
        nonlocal changed_same, changed_cross

        def repl(match: re.Match[str]) -> str:
            nonlocal changed_same, changed_cross
            prefix, raw, suffix = match.group(1), match.group(2), match.group(3)
            file_part, fragment, extra = split_target(raw)
            if not file_part or file_part.startswith(SKIP_PREFIXES):
                return match.group(0)
            resolved = (old_parent / file_part)
            mapped = map_target(resolved, mapping)
            if mapped is None:
                # Pre-existing missing or escaped link: leave it.
                return match.group(0)
            label = prefix[prefix.find("[") + 1 : prefix.rfind("]")]
            dest_rel = mapped.relative_to(ROOT).as_posix()
            dest_pack = pack_of(dest_rel)
            # A copied module must not keep relative paths that climb out of
            # the pack. Cross-pack and pack-to-collection links become optional
            # wiki references.
            cross = current_pack is not None and dest_pack != current_pack
            if cross:
                changed_cross += 1
                wiki = wiki_for(mapped if mapped.exists() else ROOT / dest_rel, label)
                bang = "!" if prefix.startswith("!") else ""
                return f"{bang}{wiki}"
            relative = Path(os.path.relpath(mapped, current.parent)).as_posix()
            if file_part.endswith("/") and not relative.endswith("/"):
                relative += "/"
            new_link = f"{prefix}{relative}{fragment}{extra}{suffix}"
            if new_link != match.group(0):
                changed_same += 1
            return new_link

        return MD_LINK.sub(repl, segment)

    pieces = FENCE.split(text)
    rebuilt = []
    for index, piece in enumerate(pieces):
        rebuilt.append(piece if index % 2 else replace_segment(piece))
    new_text = "".join(rebuilt)
    if new_text != text and not dry_run:
        current.write_text(new_text, encoding="utf-8")
    return changed_same, changed_cross


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    mapping = rename_map()
    inverse = invert(mapping)
    same = cross = files = 0
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in {".git", "bin"}:
            continue
        old = inverse.get(relative.as_posix(), relative.as_posix())
        s, c = rewrite_file(path, old, mapping, args.dry_run)
        if s or c:
            files += 1
            same += s
            cross += c
    action = "would rewrite" if args.dry_run else "rewrote"
    print(f"{action} {same} in-pack/collection link(s) and {cross} cross-pack link(s) in {files} file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
