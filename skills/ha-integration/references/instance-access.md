# Instance access

How to reach the local Home Assistant instance. Determine connection in **precedence order** and record which mode you are in before doing any work.

## Precedence

1. **Explicit URL + token** — a URL and long-lived access token supplied for the task, or the `HA_URL`/`HA_TOKEN` environment variables.
2. **Configuration directory** — a discoverable local Home Assistant configuration directory (no API access, but file-based integrations and local validation work).
3. **Offline mode** — nothing reachable; produce artifacts and validate offline only.

## 1. URL + token (API access)

Use this branch when you have an instance URL and a **long-lived access token**.

Environment variables (preferred — keeps secrets out of files):

```bash
export HA_URL="http://homeassistant.local:8123"
export HA_TOKEN="<long-lived access token>"
```

Verify access with the bundled helper:

```bash
python3 scripts/ha.py health
```

A successful health check prints the instance version and basic info from `GET /api/`.

**Getting a long-lived token:** Home Assistant → your profile page → *Security* → *Long-Lived Access Tokens* → *Create Token*. The token is shown once; store it in the environment or `secrets.yaml`, never inline in config files.

## 2. Configuration directory (file access only)

When there is no URL/token but a local configuration directory exists, target it for file-based integrations and local validation. Common locations:

- Linux/standalone: `~/.homeassistant/`
- Home Assistant OS / Container: `/config`
- Custom installs: wherever `configuration.yaml` lives

Detect it by looking for `configuration.yaml`:

```bash
ls ~/.homeassistant/configuration.yaml 2>/dev/null || ls /config/configuration.yaml 2>/dev/null
```

With only a config directory you can:

- Edit `configuration.yaml`, `automations.yaml`, `scripts.yaml`, `scenes.yaml`, `secrets.yaml`
- Add files under `custom_components/<domain>/`
- Validate locally if `hass` is available: `hass --script check_config -c <config_dir>`

You **cannot** call services, reload, or read live entity state without the API.

## 3. Offline mode

When no connection information and no configuration directory are found, report that **no live instance is available** and proceed in offline mode:

- Still produce the requested artifacts (configuration, templates, or component source).
- Validate with `python3 scripts/validate_offline.py <files...>`.
- Mark every step that needs a live instance (restart, reload, UI config, runtime checks) as **unverified**.
