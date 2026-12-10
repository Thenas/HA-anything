# Proposal

## Why

After the `ha-integration` capability connects a device or service into Home Assistant, it stops at documenting the result and leaves the newly created entities absent from any dashboard. Users expect a freshly integrated device to appear in the UI, but the agent has no step for that, and its dashboard guidance is out of date: it assumes YAML-mode dashboards (`ui-lovelace.yaml` with `views[].cards`), while modern Home Assistant (2026.x) stores dashboards in storage mode and exposes them only through the WebSocket API — the REST `/api/lovelace/*` endpoints are gone, and in `type: sections` views cards live under `view.sections[].cards`, not `view.cards`.

## What Changes

- Add a **"surface on dashboard"** step to the core integration workflow: after new entities are confirmed live, the agent offers to put them on a Lovelace dashboard and, when the user accepts, does it.
- Add a `references/dashboard.md` documenting the current dashboard model — storage mode, sections views, the `lovelace/*` WebSocket commands (`dashboards/list`, `config`, `dashboards/create`, `config/save`), and card patterns.
- Add a `scripts/lovelace.py` helper (stdlib-only WebSocket client) for listing, reading, creating, and saving dashboards.
- Update the core `SKILL.md` (workflow step + references index) and correct the outdated dashboard section of `references/automations.md`.

## Capabilities

### New Capabilities

<!-- none — this extends the existing ha-integration capability -->

### Modified Capabilities

- `ha-integration`: add a requirement that the agent surface newly-integrated entities on a dashboard (using the current WebSocket dashboard mechanism), replacing the outdated dashboard assumptions.

## Impact

- **New files**: `skills/ha-integration/references/dashboard.md`, `skills/ha-integration/scripts/lovelace.py`.
- **Modified files**: `skills/ha-integration/SKILL.md`, `skills/ha-integration/references/automations.md`.
- **No breaking changes**: additive step and new reference/helper; existing files only gain content or correct stale guidance.
- **Dependencies**: live dashboard edits require a reachable Home Assistant instance over WebSocket (`ws://<host>:8123/api/websocket`); without one, the agent produces the card/view configuration as an artifact and marks it unverified.
- **Ordering note**: the `ha-integration` capability currently lives in the complete-but-unarchived `add-ha-integration-agent` change. That change must be archived (or its specs synced) first so `ha-integration` exists in `openspec/specs/` before this delta is archived.
