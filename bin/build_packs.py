#!/usr/bin/env python3
"""Generate pack manifests, per-pack indexes and the collection catalogue.

Deterministic by construction: files are sorted, JSON uses indent 2, and no
timestamps are written. A second run produces an identical byte stream.

    python3 bin/build_packs.py
    python3 bin/build_packs.py --check
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from pack_layout import PACKS, PACKS_DIR, ROOT, pack_dir

GENERATED_NAMES = {"pack.json", "_index.json"}


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def iter_pack_files(slug: str) -> list[Path]:
    base = pack_dir(slug)
    files = []
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if path.name in GENERATED_NAMES:
            continue
        files.append(path)
    return files


def file_entry(base: Path, path: Path) -> dict[str, object]:
    raw = path.read_bytes()
    return {
        "path": path.relative_to(base).as_posix(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def pack_index(slug: str) -> dict[str, object]:
    base = pack_dir(slug)
    documents = []
    for path in sorted(base.rglob("*.md")):
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        meta = _front_matter(text)
        documents.append(
            {
                "path": path.relative_to(base).as_posix(),
                "uid": str(meta.get("uid", "")),
                "title": str(meta.get("title", "")),
                "tags": list(meta.get("tags", [])),
                "personal": meta.get("personal"),
                "bytes": len(raw),
                "sha256": sha256_bytes(raw),
            }
        )
    spec = PACKS[slug]
    return {
        "schema_version": 1,
        "slug": slug,
        "title": spec["title"],
        "version": spec["version"],
        "total_entries": len(documents),
        "documents": documents,
    }


def catalogue(manifests: list[dict[str, object]]) -> dict[str, object]:
    packs = []
    for manifest in manifests:
        packs.append(
            {
                "slug": manifest["slug"],
                "title": manifest["title"],
                "version": manifest["version"],
                "path": f"packs/{manifest['slug']}",
                "file_count": manifest["file_count"],
                "size_bytes": manifest["size_bytes"],
                "files_digest": manifest["files_digest"],
                "licence": manifest["licence"],
                "rights": manifest["rights"],
                "dependencies": manifest["dependencies"],
                "audiences": manifest["audiences"],
            }
        )
    listing = json.dumps(packs, indent=2, ensure_ascii=False) + "\n"
    return {
        "schema": "udos.knowledge.catalogue/1",
        "pack_count": len(packs),
        "packs_digest": sha256_bytes(listing.encode("utf-8")),
        "packs": packs,
    }


def render(payload: dict[str, object]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _front_matter(text: str) -> dict[str, object]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    meta: dict[str, object] = {}
    for line in text[4:end].splitlines():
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


def build() -> dict[str, str]:
    outputs: dict[str, str] = {}
    manifests: list[dict[str, object]] = []
    for slug in PACKS:
        index = pack_index(slug)
        index_text = render(index)
        outputs[str((pack_dir(slug) / "_index.json").relative_to(ROOT))] = index_text
        # Manifest needs the index bytes on disk or in this map.
        # Compute the manifest from current files plus the pending index text.
        base = pack_dir(slug)
        spec = PACKS[slug]
        files = [file_entry(base, path) for path in iter_pack_files(slug)]
        index_raw = index_text.encode("utf-8")
        files.append(
            {
                "path": "_index.json",
                "bytes": len(index_raw),
                "sha256": sha256_bytes(index_raw),
            }
        )
        files.sort(key=lambda item: str(item["path"]))
        listing = json.dumps(files, indent=2, ensure_ascii=False) + "\n"
        manifest = {
            "schema": "udos.knowledge.pack/1",
            "slug": slug,
            "title": spec["title"],
            "summary": spec["summary"],
            "version": spec["version"],
            "licence": "MIT",
            "rights": "cleared-canon",
            "personal": False,
            "dependencies": [],
            "audiences": list(spec["audiences"]),
            "file_count": len(files),
            "size_bytes": sum(int(item["bytes"]) for item in files),
            "files_digest": sha256_bytes(listing.encode("utf-8")),
            "files": files,
        }
        manifests.append(manifest)
        outputs[str((base / "pack.json").relative_to(ROOT))] = render(manifest)
    outputs["catalogue.json"] = render(catalogue(manifests))
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated pack files are stale.")
    args = parser.parse_args()

    missing = [slug for slug in PACKS if not pack_dir(slug).is_dir()]
    if missing:
        print(f"missing pack folders: {', '.join(missing)}", file=sys.stderr)
        return 1

    outputs = build()
    if args.check:
        stale = []
        for relative, text in outputs.items():
            path = ROOT / relative
            current = path.read_text(encoding="utf-8") if path.is_file() else ""
            if current != text:
                stale.append(relative)
        if stale:
            print("stale: " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"up to date: {len(PACKS)} pack(s) and catalogue.json")
        return 0

    for relative, text in outputs.items():
        path = ROOT / relative
        path.write_text(text, encoding="utf-8")
    print(f"wrote {len(PACKS)} pack manifest(s), {len(PACKS)} pack index(es) and catalogue.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
