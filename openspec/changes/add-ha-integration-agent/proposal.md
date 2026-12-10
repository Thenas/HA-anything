# Proposal

## Why

Integrating a new device, service, or data source into Home Assistant (HA) today requires an agent to know, per integration type, a different stack — REST/websocket APIs and webhooks, MQTT discovery payloads, Python custom-component structure, and YAML automations/dashboards — plus how to reach the local HA instance, apply changes, and validate them safely. There is no single reusable capability that bundles this expertise, so each integration is reinvented from scratch and errors risk corrupting a live instance.

## What Changes

Introduce a reusable **HA-integration agent capability** (a Pi skill set with supporting references, templates, and helper scripts) that specializes any agent into an HA integration expert targeting a locally-accessible Home Assistant instance. It covers four integration surfaces plus a shared core:

- **Core** — discover and connect to the local HA instance (config directory, URL + long-lived token, or environment variables); choose the right integration approach from the four surfaces; apply changes, validate them, and roll back safely; and document the result. Works against a mock/fixture when no live instance is present.
- **REST/API & webhooks** — integrate external cloud/REST services, outbound REST/notify calls, and inbound webhooks.
- **MQTT & devices** — integrate MQTT devices and DIY sensors/actuators (MQTT discovery, Zigbee/Matter, ESPHome).
- **Custom components** — scaffold and edit Python custom integrations (manifest, config flow, platforms, entities, HACS layout).
- **Automations & dashboard** — author YAML automations, scripts, templates, scenes, and Lovelace dashboards.

## Capabilities

### New Capabilities

- `ha-integration`: core agent capability — discover/connect to a local HA instance, select the right integration approach, apply and validate changes safely, and hand off to the surface-specific capabilities.
- `ha-integration/rest-api`: integrating REST APIs and webhooks into HA.
- `ha-integration/mqtt-devices`: integrating MQTT devices and DIY sensors/actuators into HA.
- `ha-integration/custom-components`: authoring Python custom components for HA.
- `ha-integration/automations`: authoring automations, scripts, templates, scenes, and dashboards.

### Modified Capabilities

<!-- none -->

## Impact

- **New files**: a `skills/ha-integration/` skill set (master `SKILL.md` plus per-surface reference docs), YAML/Python templates, and helper scripts for HA REST calls and config validation.
- **No existing code affected**: greenfield project; only new artifacts are added.
- **Dependencies**: a locally reachable Home Assistant instance for live apply/validate/reload operations; the capability must degrade gracefully (templates + offline validation) when no instance is configured.
- **Tooling**: may add a small CLI/codemode helper for HA REST interactions and YAML/config validation; reuses `hass` config-check where available.
