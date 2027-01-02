"""Canonical pack layout for the global-knowledge module collection.

One home per file. Catalogue and generators import this map; they do not
invent a second assignment. Markdown stays in the shelf folders that moved
with ``git mv``.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKS_DIR = ROOT / "packs"
SONIC = PACKS_DIR / "sonic-engineering"
UCODE = PACKS_DIR / "ucode-teletext"

PACKS: dict[str, dict[str, object]] = {
    "core": {
        "title": "Core",
        "summary": "Module contract, privacy gate, wiki-link standard and layering spec.",
        "audiences": ["marksmith", "macro", "ucode", "sonic", "offline-usb"],
        "version": "0.1.0",
    },
    "survival-offline": {
        "title": "Survival & Offline",
        "summary": "Grid-down and USB survival shelves: fire, water, shelter, medical, navigation.",
        "audiences": ["offline-usb", "marksmith", "macro"],
        "version": "0.1.0",
    },
    "food-cooking": {
        "title": "Food & Cooking",
        "summary": "Foraging, cooking and preservation. Optional Weeknights binder stays outside this pack.",
        "audiences": ["marksmith", "macro", "offline-usb"],
        "version": "0.1.0",
    },
    "making-home": {
        "title": "Making & Home",
        "summary": "DIY making, practical skills and wellbeing basics.",
        "audiences": ["marksmith", "macro"],
        "version": "0.1.0",
    },
    "general-knowledge": {
        "title": "General Knowledge",
        "summary": "Everyday reference: general, learn, places, reference and research notes.",
        "audiences": ["marksmith", "macro", "ucode"],
        "version": "0.1.0",
    },
    "science-elements": {
        "title": "Science / Elements",
        "summary": "Periodic table and everyday chemistry.",
        "audiences": ["marksmith", "macro", "ucode", "offline-usb"],
        "version": "0.1.0",
    },
    "ucode-teletext": {
        "title": "uCode & Teletext",
        "summary": "Mode 7 teletext plus GridCore, USX, prose and device-display standards.",
        "audiences": ["ucode", "marksmith"],
        "version": "0.1.0",
    },
    "sonic-engineering": {
        "title": "Sonic / Engineering",
        "summary": "Host, container and device engineering: tech shelf, datasets, container standards.",
        "audiences": ["sonic", "marksmith", "offline-usb"],
        "version": "0.1.0",
    },
}

# Repo-relative dataset and generated-doc homes after the split.
DEVICE_DATASET = SONIC / "datasets" / "device-capabilities.json"
DEVICE_DOCS = SONIC / "tech" / "devices"
SOFTWARE_CATALOGUE = SONIC / "datasets" / "distribution_catalogue.json"
SOFTWARE_LIBRARY = SONIC / "datasets" / "software-library.json"
SOFTWARE_LIBRARY_DOC = SONIC / "tech" / "software-library.md"


def pack_dir(slug: str) -> Path:
    return PACKS_DIR / slug


def pack_of(relative: str) -> str | None:
    parts = Path(relative).parts
    if len(parts) >= 2 and parts[0] == "packs" and parts[1] in PACKS:
        return parts[1]
    return None
