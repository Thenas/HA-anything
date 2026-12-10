---
name: ha-integration
description: Home Assistant integration expert for a locally-accessible Home Assistant instance. Use when the user wants to connect to Home Assistant or integrate anything into it: external REST APIs and inbound/outbound webhooks; MQTT devices and DIY sensors/actuators (MQTT discovery, Zigbee, Matter, ESPHome); Python custom components (including HACS layout); or YAML automations, scripts, templates, scenes, and Lovelace dashboards. Covers discovering/connecting to the instance (HA_URL/HA_TOKEN environment variables, a local configuration directory, or offline mode), routing to the correct integration surface, and applying, validating, and rolling back changes safely.
---

# Home Assistant Integration

Expert guidance for integrating devices, services, and data sources into a locally-accessible Home Assistant instance.

## When to use

Load this skill when the user asks to:

- Connect to or inspect a Home Assistant instance
- Integrate a device, service, API, or data source
- Add an automation, script, scene, template, or dashboard
- Add or edit a custom component

## Core workflow

Work through these steps in order.

### 1. Connect to the instance

Follow `references/instance-access.md`. Determine how to reach Home Assistant, in precedence order:

1. Explicit URL + long-lived token (task-provided, or `HA_URL`/`HA_TOKEN`)
2. A discoverable local configuration directory
3. Offline mode (no live instance)

Record which mode you are in — every later step depends on it.

### 2. Search for an existing solution

Follow `references/existing-solutions.md`. Before routing, check whether something already solves the goal, in order:

1. Official Home Assistant integration
2. HACS custom component
3. Community blueprint
4. Native device onboarding (Zigbee / Matter / ESPHome)

Prefer an existing solution when one fits; author custom configuration or a custom component only as a last resort.

### 3. Route to one integration surface

Classify the user's goal into exactly one surface:

| Goal | Surface | Reference |
| --- | --- | --- |
| External REST/cloud service, webhooks | REST/API & webhooks | `references/rest-api.md` |
| MQTT device or DIY sensor/actuator | MQTT & devices | `references/mqtt-devices.md` |
| New Python integration | Custom components | `references/custom-components.md` |
| Automations, scripts, scenes, templates, dashboards | Automations & dashboard | `references/automations.md` |

If the goal fits more than one surface, ask the user which they prefer before proceeding.

### 4. Apply changes safely

Follow `references/validation.md`. The hard rule is:

> **Back up → edit → validate → reload (or restore on failure).**

Never edit a live configuration without backing up the affected files first.

### 5. Document the result

Summarize:

- What was added or changed, and which files were modified
- Which entities, integrations, or services are exposed
- How to verify the change is live
- How to roll back

## Offline mode

When no live instance is reachable, still produce the artifacts (configuration, templates, or component source) and run offline validation with `scripts/validate_offline.py`. Mark every step that requires a live instance (restart, reload, UI configuration, runtime verification) as **unverified** in your summary.

## Secrets

- Store credentials in `secrets.yaml` (or an equivalent secrets mechanism) and reference them.
- For the API helper, use the `HA_URL` and `HA_TOKEN` environment variables.
- Never write plaintext tokens or passwords into integration configuration files.

## Bundled helpers

- `scripts/ha.py` — REST API helper: health check, get/set state, call service, reload, check config. Run `python3 scripts/ha.py --help`.
- `scripts/validate_offline.py` — offline YAML + template syntax validation. Run `python3 scripts/validate_offline.py <files...>`.
- `templates/` — copy-edit scaffolds for each surface.

## References

- `references/instance-access.md` — connecting to the local instance
- `references/existing-solutions.md` — search before you build
- `references/validation.md` — backup / validate / reload / rollback
- `references/rest-api.md` — REST & webhooks
- `references/mqtt-devices.md` — MQTT & devices
- `references/custom-components.md` — custom components
- `references/automations.md` — automations & dashboard
