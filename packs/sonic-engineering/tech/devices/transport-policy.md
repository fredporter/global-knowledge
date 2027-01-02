---
title: Transport policy
tags: [knowledge, tech, devices, mesh, networking, policy]
personal: false
---
# Transport policy

A transport policy is the rule that decides what may
travel over which link. This is the general pattern
behind the planned entry in [MeshCore Devices](meshcore.md),
whose transport table splits links into private (data
allowed) and public (signal only). The policy matters
because devices have many radios and not all of them
deserve your data: the same device may whisper to a
paired neighbour, shout a beacon to strangers and relay
through a mesh, and each of those needs a different rule.

## The two classes

- **Private transports** carry commands and data. They
  are paired, encrypted and addressed to known devices:
  a mesh link between enrolled nodes, a Bluetooth link
  to a paired phone, a cable, a QR code shown to a
  person standing in front of you. If the other end is
  not a known identity, it is not private, whatever the
  radio is called.
- **Public signals** carry presence only. A beacon may
  say "a device is here" and nothing else — no names, no
  contents, no commands accepted in return. Public
  signals are for discovery and pairing bootstrap, never
  for data, because anyone in range can hear them and
  anyone can transmit a convincing copy.

The test for any new transport: who can hear this, and
who can pretend to be the other end? The answers place
it in a class; the class decides what it may carry.

## Rules that follow

1. **Commands only on private transports.** Anything that
   changes state — unlock, flash, delete, relay — needs
   an authenticated peer. A command accepted from a
   public signal is a remote control handed to the room.
2. **Discovery is not trust.** Hearing a beacon starts a
   pairing conversation; it never completes one. Pairing
   finishes with an out-of-band check a stranger cannot
   fake: a code compared on two screens, a button pressed
   on the device, a cable plugged in.
3. **Downgrade is a decision, not a fallback.** When a
   private link fails, queuing data until it returns is
   usually right; silently re-sending over a public or
   weaker link is how policy leaks. If a downgrade path
   exists, it is written down, narrow and alarmed.
4. **Relays carry sealed envelopes.** A repeater forwards
   traffic it cannot read. If a relay can read it, the
   relay is a participant and must be enrolled, named
   and trusted like one.
5. **Metadata is data.** Names, locations and activity
   patterns in beacons identify people even when payloads
   are encrypted. Public signals stay boring on purpose.
6. **Slow private beats fast public.** A 300-baud audio
   link between paired devices may carry more trust than
   a fast open hotspot. Choose transports by class first,
   speed second.

## Applying it to a new device

For each radio the device has, write one line: transport,
class, what it may carry, how pairing is proven. A device
with a radio nobody classified will classify itself, in
production, in the worst direction. The table belongs in
the device record next to its role — see
[Mesh setup pattern](mesh-setup.md) for roles and
bring-up order.

## Failure modes

- **The helpful beacon.** Presence beacons that include
  device names or owner names turn discovery into a
  tracking feed.
- **Pairing by proximity alone.** "It was nearby" is not
  identity; in a crowded room it is not even evidence.
- **Fallback leaks.** The private path fails during a
  demo, someone enables the open path "just for now",
  and now becomes the design.
- **Trusted relays by default.** A borrowed repeater
  reading plaintext traffic because encryption was
  end-to-hop instead of end-to-end.

## See also

- [MeshCore Devices](meshcore.md)
- [Mesh setup pattern](mesh-setup.md)
- [Sonic Screwdriver](screwdriver.md)
