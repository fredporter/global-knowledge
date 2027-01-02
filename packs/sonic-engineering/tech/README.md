---
uid: udos-guide-tech-20260129120000-UTC-L300AB18
title: Tech Knowledge
tags: [guide, knowledge, tech]
status: living
updated: 2026-12-01
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
authoring-rules:
  - Knowledge guides use 'guide' tag
  - Technical content for system setup
  - File-based, offline-first
personal: false
---

# Tech Knowledge Category

Everything technical in this knowledge base, and the one rule that decides what belongs
here: **uCode is the tech stack**. Programs are written in BBC BASIC and run in uCode.
uDos and uCore principles are the baseline — a sovereign host, offline first, data in
lanes, nothing destructive without a qualified profile.

If a page here can only be followed by installing another system's tooling, it is
reference material, not a uDos procedure. Mark it `status: reference` and point at the
uCode equivalent.

## Where things actually live

| Question | Answer |
| --- | --- |
| What devices do I have, and what can they run? | [device capabilities](devices/device-capabilities.md) |
| What do I do with *this* device? | one procedure per record in [devices/](devices/) |
| What software do we use at all? | [software library](software-library.md) |
| How do I program in uCode? | `~/Code/uCode/docs/uCode-User-Manual.md` |
| Chapter-by-chapter learning path | `~/Code/uCode/docs/manual/` (01 First steps → 07 Physical computing) |
| How do I revive an old machine? | [[packs/general-knowledge/learn/revival/README|learn/revival]] |
| What is pinned, and can it restore offline? | `python3 ~/Code/uCore/scripts/depot_drill.py` |

## The stack, in the order it runs

1. **uDos** — the universal layer: it preserves the host partitions and data and puts
   the ecosystem on top. It does not wipe machines to make a point.
2. **uCore** — the UI and service host: surfaces, skills, tasks, Developer workbench.
   Its API binds `127.0.0.1` and refuses non-loopback requests unless
   `UCORE_ALLOW_REMOTE=1`, which is a security boundary and not an inconvenience.
3. **uCode** — the tech stack for *knowledge*: BBC BASIC programs, teletext MODE 7,
   GridCore algebra, and the lessons that teach them.
4. **Sonic Screwdriver** — the device tool: discovery, profiles, and revival media.

## Documents in this category

| Page | What it covers | Canonical source |
| --- | --- | --- |
| [variables.md](variables.md) | Variables in uCode | uCode manual §4 |
| [control-flow.md](control-flow.md) | Control flow in uCode | uCode manual §4 |
| [data-types.md](data-types.md) | Data types in uCode | uCode manual Part 1, §4 |
| [functions.md](functions.md) | Functions and procedures in uCode | uCode manual Part 2, §4 |
| [scope.md](scope.md) | Variable scope in uCode | uCode manual Part 2, §4 |
| [ucode-mini-game.md](ucode-mini-game.md) | A worked uCode program | uCode manual §6, §7 |
| [daily-automation.md](daily-automation.md) | Automating a daily task | uCode manual, uCore skills |
| [task-manager.md](task-manager.md) | Capture/clarify/review task pattern | General reference |
| [backup-automation.md](backup-automation.md) | 3-2-1 backups, retention, restore drills | General reference |
| [report-generator.md](report-generator.md) | Dated summaries from existing records | General reference |
| [menu-system.md](menu-system.md) | Small named-choice interfaces | General reference |
| [pomodoro-guide.md](pomodoro-guide.md) | A study technique, not a device procedure | [[packs/making-home/wellbeing|wellbeing]] |
| [devices/](devices/) | Device library and generated procedures | `datasets/device-capabilities.json` |
| [software-library.md](software-library.md) | Generated software catalogue | `datasets/software-library.json` |

The generated library tables are the catalogue of record (`datasets/software-library.json` →
[software-library.md](software-library.md)). The entries below are the curated, non-generated
references that document the rest; managed-lane models/containers/toolchains and the four
platforms are intentionally table-only (named, never bound — see
`bin/check_software_library.py`).

| Entry | What it is |
| --- | --- |
| `bbcbasic-sdl-linux` | BBC BASIC for SDL 2.0 `1.44a` (from the `bbcsdl` binary string in `bbclinux.zip`); offline-restorable artifact |
| `bbcbasic-console-darwin-arm64-6c302988` | BBC BASIC Console Mode for darwin-arm64, pinned by git SHA |
| `bedstead-3.261` | Bedstead teletext font 3.261 |
| `cogsend-1.32.3` | CogSend 1.32.3 pack |
| `cogsend-1.32.3-manifest` | CogSend 1.32.3 manifest |
| `cogsend-1.32.3-manifest-sig` | CogSend 1.32.3 manifest signature |
| `deepagents-0.7.44-wheelhouse-py312-macos-arm64` | LangChain Deep Agents 0.7.44 wheelhouse (py312, macos-arm64) |
| `jekyll-flaneur` | Flâneur Jekyll theme source for udo.place; MIT covers theme code, demo content excluded, asset licences to review |
| `jekyll-moonwalk` | Moonwalk Jekyll theme source for udo.guide; MIT covers theme code, demo content excluded, asset licences to review |
| `knowledge-edition-1.1.0` | Knowledge Edition 1.1.0 |
| `muse-code-1.4.28-R10562.1-darwin-arm64` | Muse Code CLI 1.4.28 (darwin-arm64); proprietary, local retention only |
| `nanocoder` | NanoCoder 1.30.0 installer |
| `nanocoder-npm-cache` | NanoCoder 1.30.0 npm cache |
| `omnimux-0.1.0-wheelhouse-py312-macos-arm64` | OmniMux 0.1.0 wheelhouse (py312, macos-arm64); licence NOASSERTION with reason in the catalogue |
| `pnpm-10.33.0` | pnpm 10.33.0 artifact (the `toolchains` lane rebuilds from this pin) |
| `retro-fonts` | Retro font set (teletext, C64, ZX, VGA, emoji) |
| `sonic-font-collection` | Sonic font collection (curated, with manifest) |
| `ucode-dev-requirements` | uCode development requirements wheelhouse (py312, macos-arm64) |
| `ucode-amiga` | Amiga emulator/core research spike (uCode library program); Kickstart and disk media user-supplied only, nothing distributed |
| `ucode-apple-panic` | Apple Panic (uCode library program) |
| `ucode-bob-parade` | BBC BASIC BOB Parade parser fixture (uCode library program); never engine-run |
| `ucode-basic-lab` | BBC BASIC Lab (uCode library program) |
| `ucode-eamon` | Eamon (uCode library program) |
| `ucode-elite` | Elite research capsule (uCode library program) |
| `ucode-elite-basic-prototype` | Elite prototype in BBC BASIC (uCode library program) |
| `ucode-knight-orc` | Knight Orc (uCode library program) |
| `ucode-nethack-basic-prototype` | NetHack prototype in BBC BASIC (uCode library program) |
| `ucode-nethack-upstream` | NetHack upstream (uCode library program) |
| `ucode-repton` | Repton (uCode library program) |
| `ucode-tile-fixture` | Tile Fixture CC0 vertical slice (uCode library program) |
| `ucode-uconstruct` | uConstruct (uCode library program) |

## Rules for writing here

- A device page is **generated** from the capability dataset. Edit the dataset, not the page.
- A procedure says which command the reader runs. If it cannot, it is advice.
- Never claim a rung a device has not earned: `unverified` → `observed` → `verified` →
  `qualified`, and a datasheet never rises above `unverified`.
- Do not tell anyone to flash a device that has no qualified profile.
- Identifiers (serials, MACs) are personal and stay in `~/Vault`, never in canon.


## Database Links

| Database | Table | Link Type |
| -------- | ----- | --------- |
| `devices.db` | `devices` | `documentation` |
| `devices.db` | `firmware_packages` | `reference` |
| `wizard/scripts.db` | `wizard_scripts` | `provisioning` |

## Tags

- `#meshcore` - MeshCore networking
- `#screwdriver` - Sonic Screwdriver tools
- `#firmware` - Device firmware
- `#radio` - Radio communication
- `#networking` - Network setup
- `#offline` - Offline-first methods

---

## MeshCore Layer (600-650)

Device management for peer-to-peer mesh networking.

### Device Types

| Type | Symbol | Purpose |
| ---- | ------ | ------- |
| Node | ⊚ | Primary hub |
| Gateway | ⊕ | Router |
| Sensor | ⊗ | Monitor |
| Repeater | ⊙ | Relay |
| End Device | ⊘ | Client |

### Quick Reference

- [MeshCore Devices](devices/meshcore.md) - Device registry
- [Sonic Screwdriver](devices/screwdriver.md) - Provisioning
- [Firmware Guide](devices/firmware.md) - Updates & flashing
- [Mesh setup pattern](devices/mesh-setup.md) - Roles and bring-up order
- [Transport policy](devices/transport-policy.md) - Private data vs public signal

---

## Communication Systems

Off-grid communication methods and equipment.

### Contents

- **Radio**: HAM radio, CB, FRS/GMRS
- **Signaling**: Visual signals, smoke, mirrors
- **Codes**: Morse code, signal flags
- **Networks**: Mesh networks, repeaters
- **Antennas**: Construction, tuning
- **No-Power Methods**: Semaphore, runners
- **Security**: Basic encryption, code words

### Off-Grid Communication

When internet/cell networks fail:

- HAM radio networks
- CB radio (limited range)
- Visual signaling
- Physical message delivery
- Community bulletin systems

---

## uDOS Integration

The uDOS device spawning system (v1.1.0+) enables:

- Peer-to-peer mesh networking
- Laptop → mobile device spawning
- No corporate ISP dependency
- Local-only communication

### Related Commands

```bash
SCREWDRIVER SCAN         # Find devices
SCREWDRIVER FLASH D1     # Provision device
MESH STATUS              # Network status
DEVICE LIST              # All devices
```

---

## Tier: Mixed (Tier 3 & 4)

- **Tier 4**: General communication methods
- **Tier 3**: Group-specific frequencies and codes

---

*Part of uDOS Knowledge Bank v1.0.2.0*

- [uCode manual](ucode-manual.md)
