# Design

## Context

Greenfield project; no code exists yet. The deliverable is an agent capability, not a running service: it must be loadable by Pi as a skill and reusable across projects. There is currently **no live Home Assistant instance** reachable on this machine (no `hass` binary, no container runtime, nothing on port 8123), so the design is offline-first and must degrade gracefully. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**

- A single discoverable skill, `ha-integration`, that a generic (ReAct-style) agent loads to become an HA-integration expert.
- Cover the four surfaces (REST/webhooks, MQTT/devices, custom components, automations/dashboard) plus a shared core (instance access, routing, safety, validation, documentation).
- Work without a live instance: produce artifacts and validate offline, marking live steps unverified.
- Keep secrets out of files (secrets.yaml / environment).

**Non-Goals:**

- Not a custom MCP server or hardcoded Pi tool.
- Not a full Home Assistant fork or framework — it composes existing HA primitives (integrations, automations, custom_components) rather than replacing them.
- Not a packaged distribution (npm/git Pi package) in this change.

## Decisions

**1. Deliverable form: an Agent Skills directory (`SKILL.md`) rather than an MCP server or native tool.**

The user wants "an agent with the capability" — that is exactly what a Pi skill provides: routed instructions plus bundled scripts/references/assets, per the [Agent Skills spec](https://agentskills.io/specification). Rationale: portable, no runtime dependency, standard across Pi/Claude/other agents. Alternative considered: an MCP server (more powerful programmatic access, but requires hosting a server and adds operational complexity for what is primarily expertise + small scripts).

**2. One master skill + reference sub-documents rather than five top-level skills.**

`SKILL.md` is the single routing entry point and shared workflow; each surface lives in `references/` and is loaded only when the agent routes there. Rationale: one name to discover and force-load (`/skill:ha-integration`), one shared safety/core workflow, no name-collision risk. Alternative considered: five skills (finer-grained loading, but duplicates the core workflow and makes routing a model decision across multiple skills).

**3. Skill layout: canonical source in-repo, installed to the global user skills directory.**

Authored at `skills/ha-integration/` in this repo (versioned, reviewable). Installed to `~/.agents/skills/ha-integration/` (the global user skills dir, where the OpenSpec skills already live) via symlink so it is reusable across projects and discovered by Pi on startup. Project-local `.agents/skills/` is not used for our skill to keep it distinct from OpenSpec's project-installed skills.

```
skills/ha-integration/
├── SKILL.md                     # routing, core workflow, safety rules
├── references/
│   ├── instance-access.md       # connect to local HA (env, config dir, token)
│   ├── existing-solutions.md    # search-before-build ladder (official/HACS/blueprints)
│   ├── rest-api.md              # REST/webhook playbook
│   ├── mqtt-devices.md          # MQTT discovery / Zigbee / Matter / ESPHome
│   ├── custom-components.md     # Python component structure & config flow
│   ├── automations.md           # automations / scripts / templates / dashboards
│   └── validation.md            # config check, reload, rollback
├── templates/                   # copy-edit scaffolds, one subdir per surface
│   ├── rest/  mqtt/  custom-component/  automations/
└── scripts/
    ├── ha.py                    # REST helper: health, get/set state, call service, reload, check config
    └── validate_offline.py      # YAML parse + template syntax check when no live HA
```

**4. HA access abstraction: environment variables + config-dir discovery, behind one helper script.**

Connection precedence is `HA_URL`/`HA_TOKEN` → discoverable config directory → offline. All live API interaction goes through `scripts/ha.py` (wrapping the HA REST API) so the agent does not hand-roll curl and so auth stays in one place. File-based integrations target the discovered config directory. Rationale: the four surfaces need both API calls (reload, service call, entity state) and file edits; a single helper keeps credentials and retry/error handling consistent. Alternative considered: file edits only — rejected because reload/service calls and entity inspection require the API.

**5. Safety: backup-before-edit, validate, restore on failure.**

Every change to a live config backs up the target files first, applies the edit, runs validation (`ha.py check-config` or `hass --script check_config` when present), and restores on failure. This is a hard rule encoded in `SKILL.md`.

**6. Offline-first validation.**

When no instance is reachable, `scripts/validate_offline.py` does YAML parsing and template-syntax checks; `SKILL.md` requires the agent to annotate any live-only steps (restart, reload, UI config) as **unverified**. This is necessary because no live HA exists today.

**7. Secrets handling.**

Credentials go in `secrets.yaml` (or `HA_TOKEN` env for the API helper) and are referenced, never inlined as plaintext in integration configs.

**8. Search before you build: prefer existing integrations, HACS components, and blueprints.**

Before authoring a custom component or hand-written configuration, the agent checks whether something already solves the goal, in order: official HA integration → HACS custom component → community blueprint → native device onboarding (Zigbee/Matter/ESPHome) → author from scratch. Custom code and hand-written configuration are the last resort. The search runs in two modes matching the connection precedence: **live** (query the instance's installed integrations and HACS/blueprint indexes when `HA_URL`/`HA_TOKEN` or a reachable instance is available) and **offline** (consult the bundled `references/existing-solutions.md` index of well-known integrations and blueprints, marking the search unverified). Rationale: HA ships ~1000 integrations plus a large community ecosystem, so reinventing an existing solution is wasted effort and harder to maintain. Alternative considered: author-first (always write custom) — rejected because it produces redundant, lower-quality integrations.

## Risks / Trade-offs

- **No live HA to test against** → offline checks may miss runtime/schema errors. Mitigation: pin target HA version in references; run `check_config` and a mock/fixture later (see Open Questions).
- **HA schema drift** → templates may age. Mitigation: keep templates minimal and version the HA target; validate with `check_config` when live.
- **Secrets leakage** → Mitigation: secrets.yaml + env only; `SKILL.md` forbids plaintext tokens.
- **Skill discoverability** → symlink to `~/.agents/skills/` may be missed on some setups. Mitigation: document install step and `/reload`; verify via `/skill:ha-integration`.

## Migration Plan

1. Author `skills/ha-integration/` in this repo.
2. Install: `ln -s <repo>/skills/ha-integration ~/.agents/skills/ha-integration`.
3. Reload Pi (`/reload`); verify `/skill:ha-integration` loads and advertises the skill.
4. Rollback: remove the symlink; the repo copy is unaffected.

## Open Questions

- Target HA version to pin templates against (default: latest stable at implementation time).
- Whether to also package as a Pi package (npm/git) for distribution — defer to a follow-up change.
