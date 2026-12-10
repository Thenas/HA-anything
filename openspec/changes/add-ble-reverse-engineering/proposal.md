# Proposal

## Why

When the search-before-build ladder is exhausted — no official integration, no HACS component, no blueprint, no native onboarding — the only path left is to author a custom integration. For proprietary BLE devices this path is blocked in practice: the device's protocol is undocumented, so the agent must first recover it. A BLE thermometer whose companion app performs a non-obvious handshake (auth bytes, then periodic notifications) is the canonical case. Reverse-engineering the companion app or its BLE traffic is the standard community technique, but the skill currently has no guidance for it, so each such device is a dead end.

## What Changes

Introduce a reusable **BLE reverse-engineering** capability in the `ha-integration` skill — a reference playbook, helper scripts, and a component scaffold that teach an agent to recover an undocumented BLE device protocol and author a custom integration that reproduces it:

- **Capture BLE traffic passively** (Android Bluetooth HCI snoop log, nRF sniffer) to enumerate GATT services/characteristics and observe the connection handshake.
- **Decompile the companion app** (APK/IPA) as a fallback to recover the handshake bytes and payload encoding, with legal/ToS caveats surfaced up front.
- **Reproduce the handshake** in a standalone `bleak` script, then port it into a Home Assistant custom component using HA's native Bluetooth integration.
- **Validate and document** the result (live BLE read, `check_config`, entity confirmation).

## Capabilities

### New Capabilities

- `ha-integration/ble-reverse-engineering`: recovering an undocumented BLE device protocol (from passive traffic capture and companion-app reverse-engineering) and authoring a custom integration that reproduces it.

### Modified Capabilities

<!-- none -->

## Impact

- **New files** in `skills/ha-integration/`: a `references/ble-reverse-engineering.md` playbook, a BLE helper script (`scripts/ble_scan.py` GATT enumeration + optional HCI snoop parsing), and a `templates/custom-component/` BLE component scaffold.
- **No existing code affected**: greenfield skill addition.
- **Dependencies**: a BLE adapter and the target device for live testing; the `bleak` Python library for standalone scripts; HA's native Bluetooth integration for the eventual component.
- **Legal/ToS**: reverse-engineering an app may violate its terms of service or local law (e.g. DMCA anti-circumvention). The playbook must lead with this caveat and prefer passive capture where possible.
