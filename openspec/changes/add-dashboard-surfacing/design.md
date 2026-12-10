# Design

## Context

See proposal.md for motivation. Current state: the `ha-integration` skill set has a five-step core workflow ending at "document the result", no dashboard helper script, and `references/automations.md` describes dashboards as YAML files (`ui-lovelace.yaml`, `views[].cards`) — obsolete for Home Assistant 2026.x, which stores dashboards in storage mode, serves them only over the WebSocket `lovelace/*` commands, and lays `type: sections` views out with cards under `view.sections[].cards`.

## Goals / Non-Goals

**Goals:**

- Make "surface on a dashboard" a standard, safe step of the integration workflow.
- Give the agent a zero-dependency way to read/create/save dashboards over WebSocket.
- Document the current (sections-view, WebSocket) dashboard model so agents stop producing stale YAML.

**Non-Goals:**

- Not a full dashboard designer; the agent composes existing card types, it does not render or preview cards.
- Not a replacement for the UI; it targets the same storage the frontend uses, for programmatic edits.
- Not fixing camera/stream or entity-specific card rendering issues (out of scope).

## Decisions

**1. Drive dashboards through the WebSocket API with a helper script.**

The REST `/api/lovelace/*` endpoints are gone in 2026.x and storage dashboards are cached in memory (editing `.storage/lovelace*` files is bypassed by that cache and there is no dashboard reload service). The frontend itself uses `lovelace/dashboards/list`, `lovelace/config`, `lovelace/dashboards/create`, and `lovelace/config/save` over `ws://<host>:8123/api/websocket`. Decision: a new `scripts/lovelace.py` wraps these commands. Alternatives: REST API (removed), direct `.storage` edits (cache-bypassed), a dashboard MCP server (operational overhead for what is one script).

**2. Zero-dependency stdlib WebSocket client.**

`scripts/lovelace.py` implements the client framing with only the Python standard library, matching the existing `ha.py`/`validate_offline.py` (which use `urllib`/stdlib). Rationale: avoids introducing a `websocket-client` dependency that trips the author machine's PEP 668 externally-managed environment and keeps the skill installable everywhere. Alternative: depend on `websocket-client` (nicer client but adds an install step).

**3. Placement default: new dashboard named after the device, unless the user picks an existing one.**

When surfacing, the agent asks where the entities should go; the default is a new sidebar dashboard titled after the device (e.g. "Impresora 3D") when the device is a distinct appliance, or the default dashboard when one exists. The helper supports both paths: `create` + `save`, or `config` (read) + `save` on an existing `url_path`. This mirrors what worked for the Snapmaker U1 integration that motivated this change.

**4. Safe edit: read-before-write, save the full config, verify.**

`lovelace/config/save` replaces the whole config, so the helper fetches the current config, applies a focused change, saves the full object back, then re-reads to verify — and never sends a partial card. This is encoded as a spec requirement ("Preserve existing dashboard content") and in the helper's operations.

**5. Sections-aware card placement.**

Cards in a `type: sections` view must go into `view.sections[].cards` (writing `view.cards` renders only in edit mode). The helper's "add card" operation resolves the view type: for `sections` it appends to the target section (creating a `grid` section when none exists); for a legacy `cards` view it appends to `view.cards`. The reference documents both shapes.

**6. Workflow step placement.**

Insert "surface on dashboard" as step 6, between "apply changes safely" and "document the result" (which becomes step 7). Offline mode degrades to producing the card/view config as an artifact, marked unverified.

## Risks / Trade-offs

- **Undocumented WebSocket commands may drift across HA versions** → Mitigation: `references/dashboard.md` pins the mechanism to HA 2026.x and instructs the agent to verify command names against the running version before editing; the helper raises a clear error on unexpected responses.
- **Full-config save can clobber concurrent edits** → Mitigation: read-before-write immediately before save, verify after, and document that concurrent editors must be avoided.
- **View-structure variation (sections vs legacy)** → Mitigation: helper detects the shape; reference covers both; verify step catches misplacement.
- **`ha-integration` capability not yet in main specs** → Mitigation: archive (or sync) `add-ha-integration-agent` before this change so the delta has a base; noted in proposal.md.

## Migration Plan

1. Author `skills/ha-integration/references/dashboard.md`.
2. Author `skills/ha-integration/scripts/lovelace.py`.
3. Update `skills/ha-integration/SKILL.md` (workflow step + references index) and correct `references/automations.md`.
4. Verify: `python3 scripts/lovelace.py --help` exits 0; a live smoke test lists/creates/reads/saves/deletes a throwaway dashboard against a reachable instance; offline validation of any card YAML.
5. Rollback: remove the two new files and revert `SKILL.md`/`automations.md` edits (the dashboard it created for the Snapmaker is separate and unaffected).

## Open Questions

<!-- none -->
