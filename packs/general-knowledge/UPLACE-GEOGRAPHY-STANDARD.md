---
title: uPlace geography standard
tags: [knowledge, standards, places, uplace]
personal: false
---
# uPlace geography standard

How places are named, mapped and linked across internal, self-hosted and cloud locations.

## Identity

- UID `place-<slug>` is identity; names and boundaries may change.
- Wiki link by UID per the [[packs/core/standards/WIKI-LINK-TAG-STANDARD|universal wiki link and tag standard]]; tags `place/<country>/<city>` in taxonomy form.

## Coordinates

- WGS84 decimal degrees. Prose order lat, lon; GeoJSON order lon, lat — never mix silently.
- City seeds are centre approximations, labelled seed, never for navigation.
- Elevation, precision and source recorded when an entry graduates from seed.

## Layers and offline

- Base map tiles are Depot artifacts: pinned, hashed, licence-recorded, mirrored per host.
- Place entries are markdown + seed JSON; maps render from data, entries stay readable without tiles.
- Tailnet hosts serve maps tailnet-only; published editions carry `personal: false` places only.

## Seed data

`datasets/places-seed.json` (schema `uplace-seed/1`) seeds uPlace; entries in `places/` are the readable edition of the same data. Sync, never duplicate: edit the entry, regenerate the dataset, or edit the dataset and regenerate entries — one direction per change, receipted.
