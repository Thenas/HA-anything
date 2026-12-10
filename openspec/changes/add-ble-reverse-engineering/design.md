# Design

## Context

The `ha-integration` skill already routes integration goals to one of four surfaces and, before that, searches for existing solutions (official integration → HACS → blueprint → native onboarding). This change fills the deepest rung of that ladder — "author it yourself" — for proprietary BLE devices. See proposal.md for motivation. No BLE hardware or device is guaranteed on the authoring machine, so the design is offline-first: guidance and scripts must be usable to *prepare* a reverse-engineering session without hardware, with live capture/validation marked unverified until run.

## Goals / Non-Goals

**Goals:**

- A single reference playbook, `references/ble-reverse-engineering.md`, that takes an agent from "undocumented BLE device" to "custom integration reproducing its protocol".
- A GATT-enumeration helper script (`scripts/ble_scan.py`) built on `bleak` that dumps services/characteristics and their operation flags.
- A BLE component scaffold under `templates/custom-component/` using Home Assistant's native Bluetooth integration.
- A risk-ordered recovery path: passive capture first, app decompilation only as a fallback, with legal caveats stated before decompiling.

**Non-Goals:**

- Not a BLE sniffer implementation or a replacement for Wireshark/nRF tools — the playbook points to existing tools.
- Not a generic protocol reverse-engineering framework — scoped to BLE; the technique generalizes but is not covered here.
- Not a packaged distribution (npm/git Pi package) in this change.

## Decisions

**1. Risk-ordered recovery: passive capture first, decompilation second.**

The playbook leads with passive BLE traffic capture (Android Bluetooth HCI snoop log, nRF sniffer + Wireshark), which does not touch the app, and treats app decompilation (APK via `jadx`/`apktool`, IPA via binary analysis) as a fallback. Rationale: passive capture is lower legal/ToS risk and usually reveals the handshake directly; decompilation is the higher-risk, higher-effort path. Alternative considered: decompilation-first (faster for some apps) — rejected because it needlessly exposes the user to legal risk when traffic capture would have sufficed.

**2. `bleak` for standalone scripts, HA's native Bluetooth integration for the component.**

Reverse-engineering experiments use `bleak` (cross-platform, no HA runtime, direct GATT access) so the agent can discover and replay the handshake quickly. The eventual custom component uses Home Assistant's Bluetooth integration (`homeassistant.components.bluetooth` + `BluetoothServiceInfoBleak`, which wraps `bleak` under HA's adapter management) so the device integrates with HA's coordinator, `config_flow`, and entity lifecycle. Rationale: `bleak` is the right tool for the throwaway discovery loop; HA's integration is the right target for a maintainable component. Alternative considered: hand-rolling a raw `bluepy`/`pygatt` component — rejected (unmaintained/deprecated, and bypasses HA's Bluetooth coordinator).

**3. New reference + one script + one template, following the skill's existing layout.**

```text
skills/ha-integration/
├── references/
│   └── ble-reverse-engineering.md   # capture -> decompile -> replay -> component
├── scripts/
│   └── ble_scan.py                  # bleak GATT/services/characteristics dump
└── templates/custom-component/
    └── ble/                         # BLE component scaffold (manifest, __init__, const, sensor)
```

An HCI snoop parser is intentionally **not** a first-class script: the snoop log is best read in Wireshark, and a hand-rolled parser adds maintenance without much gain. The playbook documents the Wireshark filter (`btatt`) instead. Alternative considered: a `parse_hci_snoop.py` helper — deferred to a follow-up if demand appears.

**4. Legal/ToS caveat is a hard rule, not a footnote.**

The playbook opens with a rule that decompiling an app may violate its terms of service or local law (e.g. DMCA anti-circumvention in the US), and that the agent must confirm the user has the right to do so before that step. This mirrors the skill's existing hard-rule style (backup-before-edit). Rationale: this is the one step with real legal exposure; making it opt-in protects the user.

**5. Offline-first, like the rest of the skill.**

The reference and scripts can be authored and syntax-checked without hardware; live steps (scanning, capturing, replaying, entity confirmation) are annotated **unverified** until run against a real device, matching `validate_offline.py` and the skill's offline-mode contract.

## Risks / Trade-offs

- **Legal/ToS exposure from decompilation** → hard rule in the playbook; prefer passive capture; require explicit user confirmation.
- **No BLE hardware on the authoring machine** → scripts are syntax/import-checked only; live steps marked unverified (see Decision 5).
- **Protocol drift** (firmware/app updates change the handshake) → playbook records device + app + firmware version; re-capture guidance included.
- **`bleak` availability** → document install (`pip install bleak`); treat as the only external dependency beyond HA itself.
- **HA Bluetooth integration API drift** → pin the target HA version in the playbook, consistent with the existing skill.

## Migration Plan

1. Author `references/ble-reverse-engineering.md`, `scripts/ble_scan.py`, and `templates/custom-component/ble/` in this repo.
2. The skill is already symlinked at `~/.agents/skills/ha-integration/`, so the new files are picked up on the next `/reload`; no re-install needed.
3. Verify: `python3 -m py_compile scripts/ble_scan.py` and the template files; `validate_offline.py` on any YAML in the scaffold.
4. Rollback: delete the three new files; the rest of the skill is unaffected.

## Open Questions

- Whether to add a companion `parse_hci_snoop.py` helper if Wireshark is unavailable in a future environment (defer).
- Target HA version to pin the Bluetooth integration API against (default: latest stable at implementation time).
