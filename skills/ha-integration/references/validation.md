# Validation and rollback

Safety rules for applying changes to a live Home Assistant configuration.

## Hard rule

Every change to a live configuration MUST follow this sequence:

> **Back up → edit → validate → reload (or restore on failure).**

No exceptions. Treat this as a hard rule.

## 1. Back up before editing

Before modifying any live config file, copy it to a timestamped backup:

```bash
cp configuration.yaml "configuration.yaml.bak.$(date +%Y%m%d%H%M%S)"
```

For a directory (e.g. a custom component), copy the whole directory.

## 2. Edit

Make the minimal change required. Prefer the bundled `templates/` scaffolds as a starting point.

## 3. Validate

Validate before reloading:

- **With API access:** `python3 scripts/ha.py check-config` (calls `POST /api/config/core/check_config`).
- **With a local config dir + `hass`:** `hass --script check_config -c <config_dir>`.
- **Offline:** `python3 scripts/validate_offline.py <files...>` for YAML/template syntax. This checks structure only — it cannot catch HA schema or runtime errors.

A failing check must be fixed and re-validated before reloading.

## 4. Reload (or restore)

- **Validation passes:** reload the affected domain and confirm the change is live. With API access: `python3 scripts/ha.py reload <domain>` (e.g. `automation`, `mqtt`, `script`, `scene`). Some changes (e.g. `configuration.yaml` core changes, new custom components) require a full restart rather than a domain reload.
- **Validation fails:** restore the backed-up files, then report the validation error.

```bash
cp "configuration.yaml.bak.<ts>" configuration.yaml
```

## Reload vs restart

| Change | Action |
| --- | --- |
| Automations, scripts, scenes | reload `automation` / `script` / `scene` |
| MQTT entities | reload `mqtt` |
| REST/command/template sensors | restart or reload `homeassistant` core config |
| New/edited custom component | restart Home Assistant |
| `configuration.yaml` core settings | reload core config (or restart) |

## Rollback summary

1. Keep the timestamped backup until the change is confirmed live.
2. To roll back, restore the backup files and reload/restart.
3. Delete backups only after the change is verified working.
