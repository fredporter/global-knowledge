---
title: Universal wiki link and tag standard
tags: [knowledge, standards, wiki, tags, tailscale]
personal: false
---
# Universal wiki link and tag standard

One link format, written once, resolving everywhere: inside Obsidian,
on a self-hosted tailnet host, and in cloud/published editions.
Content never carries a hostname, absolute path or cloud URL. The
resolver for the location you are in supplies those.

## Canonical address

Extends the adopted uDos addressing (`fred/macbook/vault/<binder>/<uid>`,
frontmatter v2, controlled tags) by making the device segment a
resolver hint, not part of the identity:

```text
fred/vault/<binder-or-shelf>/<uid>          canonical, location-free
fred/<device>/vault/<binder>/<uid>          legacy/device-pinned alias
```

The UID is the identity. Path and title may move; the UID does not.
Every document declares `uid`, `title`, `tags`, `personal` in
frontmatter; the index (`_index.json`) maps uid to current path.

## Wiki links (authoring format)

```text
[[<uid>|Label]]                             preferred: survives moves
[[shelf/document-slug|Label]]               allowed inside one library
[[<uid>#Heading|Label]]                     heading link
[[<uid>#^block-id|Label]]                   block link
![[<uid>|Caption]]                          embed (assets stay out of git)
```

Rules: no `.md` extension, no leading slash, no hostname, no
`file://`, no absolute paths. Relative markdown links
remain valid for GitHub rendering; PublishSmith converts wiki links
to markdown/HTML links at publish time using the index. A link to an
unwritten entry is plain text marked `(planned)`, never a dead link.

## Resolution by location

| Location | Resolver | Example result |
|---|---|---|
| Internal (Obsidian, local vault) | Obsidian + uid alias | opens `Vault/<binder>/<uid>.md` |
| Self-hosted (tailnet) | MarkSmith Tailscale resolver, MagicDNS + Serve, tailnet-only HTTPS | `https://dell-mint.<tailnet>.ts.net:8443/...` or `freddy-imac` equivalent |
| Cloud (published) | PublishSmith / GitHub Pages | public URL for `personal: false` docs only |

Same document, three doors. Promotion is changing the resolver, not
rewriting links: tailnet URL today, public DNS when published.
Fail closed: a `personal: true` or access-restricted document never
resolves through the cloud door, and the tailnet door requires
tailnet identity (ACLs mirror binder access classes).

Device hints: `fred/dell-mint/...` or `fred/freddy-imac/...` pin a
host when the work is host-specific (build, USB, Apple adapters).
Unpinned links resolve to the nearest healthy host.

## Tags

Controlled taxonomy, lowercase kebab-case, nested with `/`.
Frontmatter `tags:` lists them without `#`; inline tags carry `#`.
One spelling everywhere; the checker rejects variants.

```text
binder/<binder>        kind/<kind>          show/<show>
status/<status>        access/<class>       source/<source>
shelf/<shelf>          distro/<distro>      host/<host>
```

- `distro/` names tomorrow's core distros: pods, feeds, beacons,
  nugget, binder, knowledge-bank, tomb, crypt.
- `host/` only when content is host-specific: dell-mint, freddy-imac.
- No free-form tags in published docs; propose new namespaces in
  research/ first. Tags are metadata, never identity: renaming a tag
  must not break a link.

## Checker

`python3 bin/check_wiki_links.py` validates wiki-link syntax and tag
spelling across the library, ignoring code fences. Report-only by
default; `--strict` fails on violations for the publish gate.
