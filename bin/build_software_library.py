#!/usr/bin/env python3
"""Build the software library from the systems that actually hold the artifacts.

Deterministic by construction: entries are sorted and no timestamps are written, so a
second run produces an identical byte stream.

Four sources, each the authority for its own kind of thing:

* **platforms** — a curated block in this file: uDos, uCore, uCode and Sonic. They are
  the stack, and they are declared rather than discovered because their truth lives in
  repositories, not in a catalogue.
* **the distribution catalogue** — titles and capsules the Depot can restore offline.
* **managed lanes** — Ollama models, OCI images, toolchains: owner-managed stores whose
  contents are verified by manifest id or digest, never copied into the Depot.
* **the uCode library catalogue** — the programs uCode ships and tests.

    python3 bin/build_software_library.py
    python3 bin/build_software_library.py --check
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pack_layout import SOFTWARE_CATALOGUE, SOFTWARE_LIBRARY  # noqa: E402

CATALOGUE = SOFTWARE_CATALOGUE
LIBRARY = SOFTWARE_LIBRARY
TECH_README = "packs/sonic-engineering/tech/README.md"
TECH_SCREWDRIVER = "packs/sonic-engineering/tech/devices/screwdriver.md"
TECH_LIBRARY_DOC = "packs/sonic-engineering/tech/software-library.md"
UCODE_LIBRARY = Path("~/Code/uCode/library/catalogue.json").expanduser()

PLATFORMS = [
    {
        "id": "udos",
        "kind": "platform",
        "status": "in-repo",
        "title": "uDos",
        "summary": (
            "The universal layer that preserves the host and puts the ecosystem on top of it. "
            "Reason version/licence are not pinned here: uDos is doctrine declared in this "
            "knowledge base, not a released artifact, so there is no version or licence to record."
        ),
        "version": "",
        "licence": "",
        "digest": "",
        "bytes": 0,
        "source": {"kind": "doctrine", "ref": "KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md"},
        "doc": TECH_README,
    },
    {
        "id": "ucore",
        "kind": "platform",
        "status": "in-repo",
        "title": "uCore",
        "summary": (
            "The UI and service host: surfaces, skills, tasks and the Developer workbench. "
            "Licence pinned here as MIT from the repo LICENSE (checked 2026-12-25); the repo "
            "is now ~/Code/MarkSmith (formerly uCore). Reason version is not pinned here: it lives there, "
            "not in a catalogue pin."
        ),
        "version": "",
        "licence": "MIT",
        "digest": "",
        "bytes": 0,
        "source": {"kind": "repo", "ref": "~/Code/MarkSmith"},
        "doc": TECH_README,
    },
    {
        "id": "ucode",
        "kind": "platform",
        "status": "in-repo",
        "title": "uCode",
        "summary": (
            "The tech stack for global-knowledge: BBC BASIC programs, not other systems' tools. "
            "Licence pinned here as MIT from the repo LICENSE (checked 2026-12-25); uCode is a "
            "live repo (~/Code/uCode). Reason version is not pinned here: it lives in its library catalogue, "
            "not in a catalogue pin."
        ),
        "version": "",
        "licence": "MIT",
        "digest": "",
        "bytes": 0,
        "source": {"kind": "repo", "ref": "~/Code/uCode"},
        "doc": "~/Code/uCode/docs/uCode-User-Manual.md",
    },
    {
        "id": "sonic",
        "kind": "platform",
        "status": "in-repo",
        "title": "Sonic Screwdriver",
        "summary": (
            "Hardware discovery, profiles and revival media: the device library's tool. "
            "Licence pinned here as MIT from the repo LICENSE (checked 2026-12-25); Sonic is a "
            "live repo (~/Code/SonicScrewdriver). Reason version is not pinned here: it lives there, "
            "not in a catalogue pin."
        ),
        "version": "",
        "licence": "MIT",
        "digest": "",
        "bytes": 0,
        "source": {"kind": "repo", "ref": "~/Code/SonicScrewdriver"},
        "doc": TECH_SCREWDRIVER,
    },
]


def from_catalogue() -> list[dict]:
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    entries = []
    for title in data.get("titles", []):
        for edition in title.get("editions", []):
            for capsule in edition.get("capsules", []):
                entries.append({
                    "id": capsule["id"],
                    "kind": "artifact",
                    "title": f"{title['title']} {capsule.get('version', '')}".strip(),
                    "summary": title.get("summary", ""),
                    "status": "in-depot",
                    "version": capsule.get("version", ""),
                    "licence": title.get("license", ""),
                    "digest": capsule.get("sha256", ""),
                    "bytes": capsule.get("bytes", capsule.get("size_bytes", 0)),
                    "source": {"kind": "depot-capsule", "ref": capsule["id"]},
                    "doc": TECH_LIBRARY_DOC,
                })
    return entries


def _lane_metadata(lane: dict, name: str) -> dict:
    """Per-entry version/licence recorded under a lane's `metadata` block.

    The recorded value wins; otherwise the tag after the last ':' is the
    version (a `:latest` tag records an empty version with a reason). A
    missing licence records NOASSERTION with a reason rather than `""`
    silently. Sources are kept out of the library: the catalogue records
    where each fact came from.
    """
    meta = (lane.get("metadata") or {}).get(name) or {}
    tag = name.rsplit(":", 1)[-1] if ":" in name else ""
    version = meta.get("version")
    if version is None:
        version = "" if tag in ("", "latest") else tag
    licence = meta.get("licence") or "NOASSERTION"

    summary = ""
    if not version:
        reason = meta.get("version_reason") or "mutable tag; the recorded digest/manifest id pins the installed instance"
        summary += f" Reason version is not recorded: {reason}."
        if licence == "NOASSERTION":
            summary += " "
    if licence == "NOASSERTION":
        reason = meta.get("licence_reason") or "no licence metadata recorded for this entry in the catalogue"
        summary += f"Reason licence is NOASSERTION: {reason}."
    source = meta.get("licence_source")
    if source and licence != "NOASSERTION":
        summary += f" Licence source: {source}."
    return {"version": version, "licence": licence, "summary_suffix": summary}


def from_lanes() -> list[dict]:
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    entries = []
    kinds = {"ollama-models": "model", "oci-images": "container", "toolchains": "toolchain"}
    for lane in data.get("managed_lanes", []):
        kind = kinds.get(lane["id"], "lane")
        known_ids = {e["id"] for e in from_catalogue()}
        for name, reference in (lane.get("models") or {}).items():
            meta = _lane_metadata(lane, name)
            entries.append({
                "id": name.replace(":", "-").replace("/", "-"),
                "kind": kind,
                "title": name,
                "summary": f"Ollama model in the owner-managed store at {lane.get('root', '')}.{meta['summary_suffix']}",
                "status": "managed-lane",
                "version": meta["version"],
                "licence": meta["licence"],
                "digest": reference,
                "bytes": 0,
                "source": {"kind": "managed-lane", "ref": lane["id"]},
                "doc": TECH_LIBRARY_DOC,
            })
        for name, digest in (lane.get("digests") or {}).items():
            meta = _lane_metadata(lane, name)
            entry_id = name.replace(":", "-").replace("/", "-").replace(".tar.gz", "") \
                        .replace(".tgz", "")
            dup = (
                " Same digest as the like-named artifact capsule; both rows are kept "
                "(renaming either would break consumers) — see the catalogue."
                if entry_id in known_ids else ""
            )
            entries.append({
                "id": entry_id,
                "kind": kind,
                "title": name,
                "summary": f"{kind} in the owner-managed store at {lane.get('root', '')}.{meta['summary_suffix']}{dup}",
                "status": "managed-lane",
                "version": meta["version"],
                "licence": meta["licence"],
                "digest": digest,
                "bytes": 0,
                "source": {"kind": "managed-lane", "ref": lane["id"]},
                "doc": TECH_LIBRARY_DOC,
            })
    return entries


def from_ucode() -> list[dict]:
    """The programs uCode ships, so the library reflects what learners can actually run."""
    if not UCODE_LIBRARY.is_file():
        return []
    data = json.loads(UCODE_LIBRARY.read_text(encoding="utf-8"))
    return [
        {
            "id": f"ucode-{title['id']}",
            "kind": "program",
            "title": title.get("title", title["id"]),
            "summary": title.get("summary", ""),
            "status": "uCode-library",
            "version": str(title.get("year", "")),
            "licence": title.get("mediaPolicy", ""),
            "digest": "",
            "bytes": 0,
            "source": {"kind": "ucode-library", "ref": title.get("entry", "")},
            "doc": TECH_LIBRARY_DOC,
        }
        for title in data.get("titles", [])
    ]


def build() -> dict:
    entries = PLATFORMS + from_catalogue() + from_lanes() + from_ucode()
    entries.sort(key=lambda item: (item["kind"], item["id"]))
    return {
        "schema": "udos.software.library/1",
        "version": "0.1.0",
        "status": "seed",
        "description": (
            "The software library global-knowledge refers to: the uDos stack, the artifacts "
            "the Depot restores, the models and images the host manages, and the programs "
            "uCode ships. Generated from its sources; do not hand-edit."
        ),
        "authoring": {
            "owners": ["Wizard"],
            "kinds": ["platform", "artifact", "model", "container", "toolchain", "program"],
            "statuses": ["in-repo", "in-depot", "managed-lane", "uCode-library"],
            "doctrine": [
                "uCode is the tech stack for global-knowledge, not other systems' tools",
                "uDos and uCore principles are the baseline for everything here",
                "canon cites public pins only; managed lanes are named, never bound",
                "a Depot file that no manifest entry declares is untracked, not tracked",
            ],
        },
        "entries": entries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    text = json.dumps(build(), indent=2) + "\n"
    if args.check:
        current = LIBRARY.read_text(encoding="utf-8") if LIBRARY.is_file() else ""
        if current != text:
            print(f"stale: {LIBRARY.relative_to(ROOT)} does not match its sources", file=sys.stderr)
            return 1
        print(f"up to date: {LIBRARY.relative_to(ROOT)}")
        return 0

    LIBRARY.write_text(text, encoding="utf-8")
    print(f"wrote {LIBRARY.relative_to(ROOT)} ({len(json.loads(text)['entries'])} entries)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

