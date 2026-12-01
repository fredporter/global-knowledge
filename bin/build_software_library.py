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
CATALOGUE = ROOT / "datasets" / "distribution_catalogue.json"
LIBRARY = ROOT / "datasets" / "software-library.json"
UCODE_LIBRARY = Path("~/Code/uCode/library/catalogue.json").expanduser()

PLATFORMS = [
    {
        "id": "udos",
        "kind": "platform",
        "status": "in-repo",
        "title": "uDos",
        "summary": "The universal layer that preserves the host and puts the ecosystem on top of it",
        "source": {"kind": "doctrine", "ref": "KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md"},
        "doc": "tech/README.md",
    },
    {
        "id": "ucore",
        "kind": "platform",
        "status": "in-repo",
        "title": "uCore",
        "summary": "The UI and service host: surfaces, skills, tasks and the Developer workbench",
        "source": {"kind": "repo", "ref": "~/Code/uCore"},
        "doc": "tech/README.md",
    },
    {
        "id": "ucode",
        "kind": "platform",
        "status": "in-repo",
        "title": "uCode",
        "summary": "The tech stack for global-knowledge: BBC BASIC programs, not other systems' tools",
        "source": {"kind": "repo", "ref": "~/Code/uCode"},
        "doc": "~/Code/uCode/docs/uCode-User-Manual.md",
    },
    {
        "id": "sonic",
        "kind": "platform",
        "status": "in-repo",
        "title": "Sonic Screwdriver",
        "summary": "Hardware discovery, profiles and revival media: the device library's tool",
        "source": {"kind": "repo", "ref": "~/Code/SonicScrewdriver"},
        "doc": "tech/devices/screwdriver.md",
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
                    "bytes": capsule.get("bytes", 0),
                    "source": {"kind": "depot-capsule", "ref": capsule["id"]},
                    "doc": "tech/software-library.md",
                })
    return entries


def from_lanes() -> list[dict]:
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    entries = []
    kinds = {"ollama-models": "model", "oci-images": "container", "toolchains": "toolchain"}
    for lane in data.get("managed_lanes", []):
        kind = kinds.get(lane["id"], "lane")
        for name, reference in (lane.get("models") or {}).items():
            entries.append({
                "id": name.replace(":", "-").replace("/", "-"),
                "kind": kind,
                "title": name,
                "summary": f"Ollama model in the owner-managed store at {lane.get('root', '')}",
                "status": "managed-lane",
                "version": "",
                "licence": "",
                "digest": reference,
                "bytes": 0,
                "source": {"kind": "managed-lane", "ref": lane["id"]},
                "doc": "tech/software-library.md",
            })
        for name, digest in (lane.get("digests") or {}).items():
            entries.append({
                "id": name.replace(":", "-").replace("/", "-").replace(".tar.gz", "")
                        .replace(".tgz", ""),
                "kind": kind,
                "title": name,
                "summary": f"{kind} in the owner-managed store at {lane.get('root', '')}",
                "status": "managed-lane",
                "version": "",
                "licence": "",
                "digest": digest,
                "bytes": 0,
                "source": {"kind": "managed-lane", "ref": lane["id"]},
                "doc": "tech/software-library.md",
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
            "doc": "tech/software-library.md",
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

