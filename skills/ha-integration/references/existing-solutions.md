# Existing solutions

Search for an existing solution **before** authoring anything custom. Custom code and hand-written configuration are the **last resort**, not the first instinct.

## The search-before-build ladder

Check these in order and stop at the first that fits:

1. **Official Home Assistant integration** — HA ships ~1000 first-party integrations. If the device or service has one, use it (Settings → Devices & Services → Add Integration).
2. **HACS custom component** — a maintained community component for something HA does not cover. Prefer a well-maintained one over writing your own.
3. **Community blueprint** — a reusable automation/script template for a common pattern (the Blueprints Exchange, or the built-in import).
4. **Native device onboarding** — Zigbee (ZHA / Zigbee2MQTT), Matter, and ESPHome devices use their native integrations and onboarding, not hand-written config (see `mqtt-devices.md`).
5. **Author it yourself** — only when none of the above fits.

## Live search (instance or network reachable)

When `HA_URL`/`HA_TOKEN` (or a reachable instance) is available:

1. Web-search for the device/service plus "home assistant integration", and for the pattern plus "home assistant blueprint".
2. Check what is already configured: inspect the config directory's `.storage/core.config_entries` (or the UI's Devices & Services list) and `python3 scripts/ha.py get-state <entity_id>` for existing entities.
3. Only if nothing suitable exists, proceed to author.

## Offline search (no instance, no network)

When offline, consult the index below and mark the search **unverified** in your summary. The index is **non-exhaustive**: absence here does not mean no solution exists — only that you could not confirm one offline.

### Common official integrations (by category)

| Category | Integrations |
| --- | --- |
| Lighting | `hue`, `lutron`, `tradfri`, `wled`, `deconz`, `zwave_js`, `zha` |
| Climate | `nest`, `ecobee`, `honeywell`, `sensibo`, `generic_thermostat` |
| Energy & power | `shelly`, `energy` (dashboard), `sense`, `emporia_vue` |
| Media | `spotify`, `cast`, `sonos`, `plex`, `kodi`, `apple_tv` |
| Presence | `unifi`, `nmap_tracker`, `bluetooth`, `mqtt_room`, `device_tracker` |
| Notifications | `mobile_app`, `telegram`, `slack`, `discord` |
| Environment sensors | `template`, `rest`, `scrape`, `mqtt`, `esphome`, `weather` |
| Covers | `cover` (template), `somfy`, `bond` |
| Vacuum | `roborock`, `irobot`, `valetudo` |
| Cameras & security | `onvif`, `reolink`, `ring`, `amcrest`, `frigate`, `blue_iris` |

### Common blueprint patterns

- Appliance finished (washer / dryer / dishwasher power drop)
- Low battery notification
- Motion-triggered lighting
- Presence-based away / home mode
- Garage door left open
- Leak / water detection alert
- Camera snapshot on doorbell press

## Rule

> Prefer the existing solution when one fits. Author custom configuration or a custom component only when the ladder is exhausted.
