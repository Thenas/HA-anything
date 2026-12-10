<div align="center">

<img src="logo.webp" alt="HA-anything logo" width="200">

# HA-anything

**Integrate any device, service, or API into Home Assistant — through your coding agent.**

Load the skill and your agent becomes a Home Assistant integration expert:<br />
REST & webhooks, MQTT devices, Python custom components, and YAML automations & dashboards —<br />
applied safely, validated, and rolled back when things go wrong.

[![license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](LICENSE)

</div>

## What it does

`ha-integration` is a reusable **agent skill** that specializes any coding agent
(Pi, Claude, and other skill-compatible agents) into a Home Assistant integration
expert for a locally-accessible instance. Instead of reinventing the wheel per
integration, the agent loads one skill that covers:

- **Discovering and connecting** to your Home Assistant instance (`HA_URL` / `HA_TOKEN`,
  a local configuration directory, or offline mode).
- **Searching before building** — official integrations → HACS components → community
  blueprints → native onboarding, with custom code as the last resort.
- **Four integration surfaces** (below), each with a reference playbook and copy-edit templates.
- **Applying changes safely** — backup → edit → validate → reload (or restore on failure).
- **Documenting** what changed, what's exposed, and how to roll back.

## Integration surfaces

| Surface | What it covers |
| --- | --- |
| **REST / API & webhooks** | External REST/cloud services, outbound REST commands/notify, inbound webhooks, RESTful sensor polling |
| **MQTT & devices** | MQTT discovery, manual YAML, Zigbee / Matter / ESPHome adoption |
| **Custom components** | Python integrations: `manifest.json`, `config_flow.py`, platforms, entities, HACS layout |
| **Automations & dashboards** | Automations, scripts, scenes, templates, and Lovelace dashboards |

## Repository layout

```
skills/ha-integration/          # the skill (canonical source)
├── SKILL.md                    # routing, core workflow, safety rules
├── references/                 # per-surface playbooks + instance access + validation
├── templates/                  # copy-edit scaffolds (rest/ mqtt/ custom-component/ automations/)
└── scripts/
    ├── ha.py                   # HA REST helper (health, get/set state, call service, reload, check config)
    └── validate_offline.py     # offline YAML + template syntax validation

openspec/                       # spec-driven development (proposals, specs, designs, tasks)
```

## Install

Symlink the skill into your agent's user skills directory:

```bash
ln -s "$PWD/skills/ha-integration" ~/.agents/skills/ha-integration
```

Then reload your agent and force-load it with `/skill:ha-integration` (Pi) or the
equivalent for your agent runtime.

### Using the API helper

```bash
export HA_URL="http://homeassistant.local:8123"
export HA_TOKEN="<long-lived access token>"

python3 skills/ha-integration/scripts/ha.py health
python3 skills/ha-integration/scripts/ha.py get-state sensor.example
python3 skills/ha-integration/scripts/validate_offline.py <files...>
```

Credentials stay in environment variables or `secrets.yaml` — never inline in config files.

## Safety

Editing a live Home Assistant configuration is risky. The skill enforces a hard rule:

> **Back up → edit → validate → reload (or restore on failure).**

When no live instance is reachable, it still produces the artifacts and validates them
offline, marking any live-only step (restart, reload, runtime checks) as **unverified**.

## Development

This project is developed spec-first with [OpenSpec](https://github.com/Fission-AI/OpenSpec).
Changes live in `openspec/changes/` with a proposal, spec deltas, design, and tasks each.

## License

[MIT](LICENSE)
