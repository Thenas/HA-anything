# Tasks

## 1. Skill scaffolding

- [x] 1.1 Create `skills/ha-integration/SKILL.md` with valid frontmatter (`name: ha-integration`, a routing `description` ≤1024 chars covering all four surfaces + core) and verify the file parses and the frontmatter fields are present
- [x] 1.2 Create the directory layout `references/`, `templates/{rest,mqtt,custom-component,automations}/`, `scripts/` and verify each directory exists
- [x] 1.3 Install the skill via symlink `ln -s <repo>/skills/ha-integration ~/.agents/skills/ha-integration` and verify the symlink resolves to the repo copy

## 2. Core workflow

- [x] 2.1 Write `references/instance-access.md` documenting connection precedence (`HA_URL`/`HA_TOKEN` → config directory → offline) and verify it states all three branches and the offline fallback
- [x] 2.2 Implement `scripts/ha.py` wrapping the HA REST API (health check, get/set state, call service, reload, check config) reading `HA_URL`/`HA_TOKEN` from env, and verify `python3 scripts/ha.py --help` exits 0 and the health subcommand returns a clear error when no instance is configured
- [x] 2.3 Implement `scripts/validate_offline.py` (YAML parse + template syntax check) and verify it rejects malformed YAML and accepts valid YAML/templates with exit codes 1 and 0 respectively
- [x] 2.4 Write `references/validation.md` documenting backup-before-edit, `check_config`, reload, and restore-on-failure, and verify it states the backup/validate/restore sequence as a hard rule
- [x] 2.5 Write the `SKILL.md` core workflow section (routing to the four surfaces, offline annotation of live steps, secrets handling) and verify it references the bundled files by relative path and forbids plaintext secrets

## 3. REST/API & webhooks

- [x] 3.1 Write `references/rest-api.md` covering inbound webhooks, outbound REST commands/notify, and RESTful sensor polling, and verify each of the three patterns is documented with an example
- [x] 3.2 Add REST/webhook templates under `templates/rest/` (webhook automation, RESTful command, RESTful sensor) and verify each template is valid YAML via `validate_offline.py`

## 4. MQTT & devices

- [x] 4.1 Write `references/mqtt-devices.md` covering MQTT discovery, manual YAML, and Zigbee/Matter/ESPHome adoption, and verify it states discovery is preferred with manual YAML as fallback
- [x] 4.2 Add MQTT templates under `templates/mqtt/` (sensor, switch, discovery payload) and verify each template is valid YAML via `validate_offline.py`

## 5. Custom components

- [x] 5.1 Write `references/custom-components.md` covering `manifest.json`, `__init__.py`, `const.py`, platforms/entities, `config_flow.py`, and HACS layout, and verify the document lists every required file and the HACS requirements
- [x] 5.2 Add a custom-component scaffold under `templates/custom-component/` (manifest, `__init__.py`, `const.py`, one sensor platform) and verify the Python files parse with `python3 -m py_compile`

## 6. Automations & dashboard

- [x] 6.1 Write `references/automations.md` covering automations, scripts, scenes, templates, and Lovelace dashboards, and verify each artifact type is documented with an example
- [x] 6.2 Add automation/dashboard templates under `templates/automations/` (automation, script, scene, dashboard card) and verify each is valid YAML via `validate_offline.py`

## 7. Integration verification

- [x] 7.1 Reload Pi and confirm the skill is advertised, then force-load `/skill:ha-integration` and verify the skill's instructions load
- [x] 7.2 Run a dry-run integration request with no live instance (e.g., "integrate a temperature MQTT sensor") and verify the agent produces valid artifacts, applies offline validation, and marks live steps unverified

## 8. Search before build

- [x] 8.1 Write `references/existing-solutions.md` documenting the search-before-build ladder (official integrations → HACS components → blueprints → native onboarding → author) and the live/offline search modes, and verify it states custom code is the last resort
- [x] 8.2 Update `SKILL.md` core workflow to insert a "search for an existing solution" step before routing and reference `references/existing-solutions.md`, and verify the routing section points to the search-first step
