---
title: World parameters audit
tags: [knowledge, research, datasets, provenance]
personal: false
---
# World parameters audit

Status: evidence for maintainer review, 2026-12-25. Scope: every
block of `datasets/world_parameters.json`, which the
[[packs/sonic-engineering/datasets/provenance|provenance register]] listed as its one
unsourced dataset. The dataset now carries a `source` block naming
the authority for each section; this file is the working behind it.
No value changed in this audit — the diff is the source note only,
so the [length conversion evidence manifest](length-conversions.evidence.json)
hash was refreshed after that diff review, per its own rule.

## Exact by definition

These cannot go stale; they are conventions, not measurements.

- Astronomical unit: 149597870.7 km. The IAU defined the AU in 2012
  as exactly 149597870700 m.
- Standard gravity: 9.80665 m/s², the conventional value adopted by
  the 3rd CGPM in 1901.
- Length: inch 0.0254 m, foot 0.3048 m, yard 0.9144 m, mile
  1609.344 m (international yard and pound agreement, 1959) and
  nautical mile 1852 m. The first four are already covered by the
  [length conversion seed audit](length-conversions.md) and match
  `datasets/length_conversions.json`.
- Mass: pound 0.45359237 kg exactly (1959 agreement); ounce
  0.028349523125 kg is exactly one sixteenth of that. Gram and
  tonne are SI prefix factors.
- Temperature: kelvin–Celsius offset 273.15 exactly.
- Time: Julian year 365.25 days by IAU definition. The 86400-second
  day and 3600-second hour are nominal — leap seconds are not
  modelled, and consumers needing UTC exactness must not use this
  file for it.

## Conventional and derived Earth figures

- Equatorial radius 6378.137 km and polar radius 6356.752 km are
  the WGS84 reference ellipsoid (polar value rounded from
  6356.7523142 km). Mean radius 6371.0 km is the usual rounded
  figure.
- Equatorial circumference 40075.017 km recomputes as 2π ×
  6378.137 = 40075.0167 km. Surface area 510072000 km² is the
  commonly quoted ellipsoid area; a sphere of mean radius gives
  510064472 km², a 0.0015% difference, so the stored figure is the
  ellipsoid one, correctly.
- Mass 5.9722e24 kg and sidereal rotation period 23.93447 hours
  are rounded standard reference values.
- Escape velocity 11.186 km/s recomputes from the stored mass and
  mean radius: √(2GM/R) = 11.1862 km/s.
- Light travel time to the Sun, 499.0 s, recomputes from the exact
  AU: 149597870.7 / 299792.458 = 499.005 s, rounded.

## Rounded and estimated celestial figures

- Planetary semi-major axes (Mercury 0.387 AU to Neptune
  30.047 AU) are standard values rounded to three decimals —
  fine for ordering, spacing and display, not for ephemeris work.
- Milky Way diameter 100000 light-years, solar distance to the
  core 26660 light-years and galactic orbital period 230 million
  years are order-of-magnitude estimates. Published ranges for all
  three are wide; treat them as orientation figures and refresh
  from a named survey before any precision use. This is the one
  part of the dataset that remains estimate-grade, and the
  `source` block now says so in the file itself.

## Verdict

With the source block landed, the dataset clears the provenance
register's rule that an unsourced dataset does not ship in an
edition — provided consumers respect the estimate-grade Milky Way
block and the nominal (leap-second-free) time block, both now
labelled in-file.

## Related

- [[packs/sonic-engineering/datasets/provenance|Dataset provenance]]
- [Length conversion seed audit](length-conversions.md)
- [Research](README.md)
