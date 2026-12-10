# Tasks

## 1. Dashboard reference

- [ ] 1.1 Write `references/dashboard.md` covering storage-mode dashboards, the `type: sections` view shape (`view.sections[].cards` vs legacy `view.cards`), the `lovelace/dashboards/list`, `lovelace/config`, `lovelace/dashboards/create`, and `lovelace/config/save` WebSocket commands, and card patterns; verify the document states where cards go in a sections view and the purpose of each command.

## 2. Helper script

- [ ] 2.1 Implement `scripts/lovelace.py` — a stdlib-only WebSocket client with `list`, `get`, `create`, `save`, and `add-card` subcommands reading `HA_URL`/`HA_TOKEN` from the environment; verify `python3 scripts/lovelace.py --help` exits 0 and it prints a clear error when no instance or token is configured.

## 3. Core workflow and routing

- [ ] 3.1 Insert a "surface on dashboard" step as step 6 of `SKILL.md`'s core workflow, referencing `references/dashboard.md` and `scripts/lovelace.py`; verify the workflow lists the step between "apply changes safely" and "document the result".
- [ ] 3.2 Update the `SKILL.md` references index and offline-mode section to include dashboard surfacing; verify the references list includes `dashboard.md` and offline mode says the card/view config is produced as an unverified artifact.
- [ ] 3.3 Correct the outdated dashboard section of `references/automations.md` to point to `references/dashboard.md` instead of the `ui-lovelace.yaml` model; verify the file no longer prescribes YAML-mode dashboards.

## 4. Integration verification

- [ ] 4.1 Run a live smoke test against a reachable instance — `list`, `create`, `get`, `save`, then delete a throwaway dashboard — and verify each subcommand returns success, the save is reflected on read-back, and the throwaway dashboard is removed afterward.

## Workflow follow-up

- Archive `add-ha-integration-agent` first so the `ha-integration` capability exists in main specs before this change's delta is archived.
- Archive this change after the project's review requirements are satisfied.
