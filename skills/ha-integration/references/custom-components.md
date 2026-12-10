# Custom components

Author Python custom integrations for Home Assistant. A component lives under `custom_components/<domain>/` in the config directory.

## Required files

Every custom component needs at least these files:

| File | Purpose |
| --- | --- |
| `manifest.json` | Component metadata: domain, name, version, dependencies, requirements, config flow flag |
| `__init__.py` | Component entry point: domain constant, `async_setup`/`async_setup_entry`, platform registration |
| `const.py` | Shared constants (`DOMAIN`, attribute keys) |
| platform module(s) | e.g. `sensor.py`, `switch.py` — entity classes for each platform |

Optional but common: `config_flow.py` (UI configuration), `strings.json` (translations), `services.yaml`, `translations/`, `icons/`.

## manifest.json

```json
{
  "domain": "example",
  "name": "Example Integration",
  "version": "0.1.0",
  "codeowners": ["@you"],
  "requirements": [],
  "dependencies": [],
  "iot_class": "local_polling",
  "config_flow": true
}
```

- `domain` must match the directory name.
- `iot_class` is required (`local_polling`, `local_push`, `cloud_polling`, `cloud_push`, `assumed_state`, `calculated`).
- `config_flow: true` enables UI setup; omit it (or set false) for YAML-only.

## __init__.py

Modern components use config entries. Define the `PLATFORMS` list and forward setup:

```python
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import DOMAIN

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.data.setdefault(DOMAIN, {})
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
```

## const.py

```python
DOMAIN = "example"
```

Keep all shared string constants here.

## Platforms and entities

Each platform module defines an `async_setup_entry` (and, for YAML-only, `async_setup_platform`) that registers entity instances. Each entity subclasses the matching base (`SensorEntity`, `SwitchEntity`, …) and sets a **stable `unique_id`**.

```python
from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    async_add_entities([ExampleSensor()])


class ExampleSensor(SensorEntity):
    _attr_name = "Example Sensor"
    _attr_unique_id = "example_sensor"

    @property
    def native_value(self):
        return "hello"
```

## config_flow.py (UI configuration)

When `config_flow: true`, implement a config flow so the component can be added from **Settings → Devices & Services**. A minimal flow subclasses `ConfigFlow`:

```python
from homeassistant import config_entries

from .const import DOMAIN


class ExampleConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="Example", data=user_input)
        return self.async_show_form(step_id="user")
```

Add an options flow (`OptionsFlow`) for settings editable after setup. Keep the flow YAML-only **only** when UI setup is deliberately out of scope — otherwise provide a config flow.

## HACS layout

For HACS distribution the repository must satisfy HACS requirements:

- `hacs.json` at the repo root declaring `{"name": "..."}` (name as shown in HACS).
- The component directory at repo root: `custom_components/<domain>/`.
- A `README.md` with install/setup instructions.
- Versioning via Git tags/releases matching `manifest.json` `version`.
- `codeowners` populated in `manifest.json`.

## Validation

- Python files must parse: `python3 -m py_compile <files>`.
- Run HA's config check when live: `python3 scripts/ha.py check-config` (or `hass --script check_config`).
- New/edited custom components require a **full Home Assistant restart** to load.
