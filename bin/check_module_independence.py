#!/usr/bin/env python3
"""Prove each knowledge pack stands alone when copied out of the collection.

For every pack the checker copies ``packs/<slug>/`` to a temporary directory
and then:

* runs the privacy gate on the copy (``personal: false`` on every markdown file);
* rebuilds the pack index and fails if it does not match the copied ``_index.json``;
* resolves every relative markdown/JSON link inside the copy;
* treats wiki-UID / cross-pack references as optional (they may dangle);
* confirms ``pack.json`` hashes match the copied files.

    python3 bin/check_module_independence.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from pack_layout import PACKS, ROOT, pack_dir

MD_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
WIKI_LINK = re.compile(r"!?\[\[([^\]]+)\]\]")
FENCE = re.compile(r"```.*?```", re.DOTALL)
FRONT_MATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def copy_pack(slug: str, dest: Path) -> None:
    shutil.copytree(pack_dir(slug), dest, dirs_exist_ok=False)


def privacy(copy_root: Path) -> tuple[int, list[str]]:
    result = subprocess.run(
        [sys.executable, str(ROOT / "bin" / "check_privacy.py"), "--root", str(copy_root)],
        capture_output=True,
        text=True,
        check=False,
    )
    failures = []
    if result.returncode != 0:
        failures.append(result.stderr.strip() or result.stdout.strip() or "privacy gate failed")
    scanned = 0
    for line in result.stdout.splitlines():
        if line.startswith("privacy: scanned "):
            scanned = int(line.split()[2])
    return scanned, failures


def index_matches(copy_root: Path, slug: str) -> list[str]:
    documents = []
    for path in sorted(copy_root.rglob("*.md")):
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        meta = _front_matter(text)
        documents.append(
            {
                "path": path.relative_to(copy_root).as_posix(),
                "uid": str(meta.get("uid", "")),
                "title": str(meta.get("title", "")),
                "tags": list(meta.get("tags", [])),
                "personal": meta.get("personal"),
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
        )
    expected = {
        "schema_version": 1,
        "slug": slug,
        "title": PACKS[slug]["title"],
        "version": PACKS[slug]["version"],
        "total_entries": len(documents),
        "documents": documents,
    }
    current = (copy_root / "_index.json").read_text(encoding="utf-8")
    rendered = json.dumps(expected, indent=2, ensure_ascii=False) + "\n"
    if current != rendered:
        return [f"{slug}: copied _index.json does not match the copied markdown"]
    return []


def relative_links(copy_root: Path) -> tuple[int, int, list[str]]:
    resolved = 0
    optional_wiki = 0
    failures: list[str] = []
    for path in sorted(copy_root.rglob("*.md")):
        relative = path.relative_to(copy_root).as_posix()
        text = FENCE.sub("", path.read_text(encoding="utf-8", errors="replace"))
        optional_wiki += len(WIKI_LINK.findall(text))
        for match in MD_LINK.finditer(text):
            raw_target = match.group(2).strip()
            target = raw_target.split()[0].strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            candidate = (path.parent / file_part).resolve()
            try:
                candidate.relative_to(copy_root.resolve())
            except ValueError:
                failures.append(f"{relative}: relative link leaves the module: {target}")
                continue
            if not candidate.exists():
                failures.append(f"{relative}: missing relative target: {target}")
                continue
            resolved += 1
    return resolved, optional_wiki, failures


def manifest_hashes(copy_root: Path) -> list[str]:
    manifest_path = copy_root / "pack.json"
    if not manifest_path.is_file():
        return ["pack.json missing"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    failures = []
    listed = {entry["path"]: entry for entry in manifest.get("files", [])}
    on_disk = []
    for path in sorted(copy_root.rglob("*")):
        if not path.is_file() or path.name == "pack.json":
            continue
        relative = path.relative_to(copy_root).as_posix()
        on_disk.append(relative)
        raw = path.read_bytes()
        entry = listed.get(relative)
        if entry is None:
            failures.append(f"pack.json missing {relative}")
            continue
        digest = hashlib.sha256(raw).hexdigest()
        if entry.get("sha256") != digest or entry.get("bytes") != len(raw):
            failures.append(f"pack.json stale hash for {relative}")
    extra = sorted(set(listed) - set(on_disk))
    for path in extra:
        failures.append(f"pack.json lists missing file {path}")
    if manifest.get("dependencies") not in ([], None):
        failures.append("pack.json dependencies must be empty for a standalone module")
    if manifest.get("personal") is not False:
        failures.append("pack.json personal must be false")
    return failures


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _front_matter(text: str) -> dict[str, object]:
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
            inner = value.strip()
            if inner.startswith("[") and inner.endswith("]"):
                meta["tags"] = [
                    _unquote(item) for item in inner[1:-1].split(",") if item.strip()
                ]
        elif key in {"uid", "title"}:
            meta[key] = _unquote(value)
        elif key == "personal":
            lowered = _unquote(value).lower()
            meta["personal"] = lowered == "true" if lowered in {"true", "false"} else None
    return meta


def check_slug(slug: str) -> dict[str, object]:
    report: dict[str, object] = {"slug": slug, "ok": False}
    with tempfile.TemporaryDirectory(prefix=f"gk-pack-{slug}-") as tmp:
        copy_root = Path(tmp) / slug
        copy_pack(slug, copy_root)
        scanned, privacy_failures = privacy(copy_root)
        index_failures = index_matches(copy_root, slug)
        resolved, optional_wiki, link_failures = relative_links(copy_root)
        hash_failures = manifest_hashes(copy_root)
        failures = privacy_failures + index_failures + link_failures + hash_failures
        report.update(
            {
                "privacy_scanned": scanned,
                "relative_links_resolved": resolved,
                "optional_wiki_links": optional_wiki,
                "failures": failures,
                "ok": not failures,
            }
        )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the full report as JSON.")
    args = parser.parse_args()

    reports = [check_slug(slug) for slug in PACKS]
    failed = [report for report in reports if not report["ok"]]
    if args.json:
        print(json.dumps({"packs": reports, "failed": len(failed)}, indent=2))
    else:
        for report in reports:
            status = "OK" if report["ok"] else "FAIL"
            print(
                f"{status} {report['slug']}: privacy scanned {report['privacy_scanned']}, "
                f"relative links {report['relative_links_resolved']}, "
                f"optional wiki {report['optional_wiki_links']}, "
                f"failures {len(report['failures'])}"
            )
            for failure in report["failures"]:
                print(f"  {failure}")
        print(
            f"independence: {len(reports) - len(failed)}/{len(reports)} pack(s) stand alone"
        )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
