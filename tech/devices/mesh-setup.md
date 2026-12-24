---
title: Mesh setup pattern
tags: [knowledge, tech, devices, mesh, networking]
personal: false
---
# Mesh setup pattern

Setting up a small mesh network is mostly deciding roles
before touching radios. This is the general pattern behind
the planned entry in [MeshCore Devices](meshcore.md): a
handful of devices that find each other, relay for each
other and keep working when the internet does not. The
pattern is transport-agnostic — LoRa, Wi-Fi and Bluetooth
meshes differ in range and speed, not in the setup
decisions that matter.

## Decide roles first

Every device gets one role, written down before it is
powered on:

- **Node** — a full participant that originates and relays
  traffic.
- **Gateway** — the one device allowed to bridge the mesh
  to another network. One gateway is a design; two is a
  routing argument.
- **Repeater** — relays only, placed for coverage (high,
  central, boring) rather than convenience.
- **Sensor / end device** — originates or receives, never
  relays, so it can sleep and sip power.

A device with no role becomes a relay by accident and a
battery problem by morning.

## Bring-up order

1. **First node alone.** Generate the network identity and
   keys on one device, confirm it reports itself healthy
   with nobody to talk to. A mesh of one that errors is
   not ready for a mesh of five.
2. **Second node in the same room.** Pair them at short
   range where signal is not a variable. Prove enrolment,
   naming and a round-trip message before distance enters
   the experiment.
3. **Place, then test.** Move devices to their real
   positions one at a time, checking signal and packet
   loss after each move. Two moves at once makes every
   failure ambiguous.
4. **Add the gateway last.** A mesh that only works with
   its gateway up is a star wearing a costume. Prove
   local traffic survives the gateway being switched off.
5. **Kill a node on purpose.** Pull power on a relay and
   watch traffic re-route. Self-healing that has never
   been observed is a hope, not a feature.

## Placement rules

- Height beats power: a repeater a metre higher usually
  outperforms a stronger radio at desk level.
- Every node should hear at least two others. A node that
  hears exactly one is a leaf; if that neighbour dies, so
  does it.
- Keep relays away from metal enclosures, fridges and
  other large reflectors/absorbers, and off the floor.
- Record where each device physically is. "The repeater"
  is not a location when it needs a battery at midnight.

## Health thresholds worth watching

Signal, latency, packet loss and battery are the four
numbers that predict mesh trouble. Weak signal with low
loss is fine; strong signal with rising loss means
interference, not distance, and moving closer will not
fix it. A node whose battery drains far faster than its
peers is usually relaying more than its role says — check
the role before replacing the battery.

## Failure modes

- **Everyone is a gateway.** Multiple bridges to the same
  outside network create loops and duplicate traffic.
- **Pairing at range.** Enrolling a distant node mixes
  key, naming and signal problems into one mystery.
- **The silent leaf.** A sensor heard by one neighbour
  reports happily until that neighbour is unplugged for
  unrelated reasons.
- **Undocumented keys.** The network identity living on
  one device with no backup means that device's failure
  is the network's funeral. Back keys up like data —
  see [Backup automation](../backup-automation.md).
- **Setup that only its author can repeat.** If joining a
  new device needs remembered steps, write them into the
  device record while they are fresh.

## See also

- [MeshCore Devices](meshcore.md)
- [Transport policy](transport-policy.md)
- [Firmware Management](firmware.md)
