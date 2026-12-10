# Automations & dashboard

Author Home Assistant automations, scripts, scenes, templates, and Lovelace dashboards. All YAML in this surface must validate against the HA schema (see `references/validation.md`).

## Automations

An automation is a **trigger** (+ optional **condition**) + **action**.

```yaml
- id: "motion_lights_on"
  alias: "Turn on lights on motion"
  trigger:
    - platform: state
      entity_id: binary_sensor.motion_hall
      to: "on"
  condition:
    - condition: sun
      after: sunset
  action:
    - service: light.turn_on
      target:
        entity_id: light.hall
```

- Give each automation a stable `id` so it can be edited from the UI.
- Multiple triggers are OR'd; multiple conditions are AND'd.
- Register it in `automations.yaml` (the `automation:` integration's file).

## Scripts

A script is a reusable action sequence exposed as a service (`script.<name>`).

```yaml
# scripts.yaml
goodnight:
  alias: "Goodnight routine"
  sequence:
    - service: light.turn_off
      target:
        entity_id: light.bedroom
    - service: cover.close_cover
      target:
        entity_id: cover.bedroom
```

Invoke from an automation or the UI via `script.goodnight`.

## Scenes

A scene captures a set of entity states, restorable in one call.

```yaml
# scenes.yaml
- id: "movie_night"
  name: "Movie night"
  entities:
    light.living_room:
      state: "on"
      brightness: 80
    cover.living_room:
      state: "closed"
```

Activate with `scene.turn_on` and target `scene.movie_night`.

## Templates

Templates use Jinja2 to derive values from entity states. Always add a **sensible fallback** for unavailable entities.

```jinja2
{{ states('sensor.outdoor_temperature') | float(0) }}
{{ states('binary_sensor.door') | default('unknown') }}
{{ 'Above 20' if states('sensor.outdoor_temperature') | float(0) > 20 else '20 or below' }}
```

- `states('entity')` returns the current state string (or `'unknown'`).
- `states()` (plural) returns a `State` object with `.attributes`.
- Use `| float`, `| int`, `| default(...)` filters to avoid template errors when a state is unavailable.

## Lovelace dashboards

A dashboard is a YAML view of cards referencing entities.

```yaml
# ui-lovelace.yaml
views:
  - title: Living room
    cards:
      - type: entities
        title: Climate
        entities:
          - climate.living_room
          - sensor.living_room_temperature
      - type: gauge
        entity: sensor.living_room_temperature
        min: 0
        max: 40
```

- Card types include `entities`, `gauge`, `glance`, `history-graph`, `markdown`, `weather-forecast`, and more.
- Every card references real entity IDs with a valid `type`.

## Validation

- Render every template for syntax errors and run `python3 scripts/validate_offline.py` on the YAML.
- When live, `python3 scripts/ha.py check-config` catches schema errors.
- Reload `automation`, `script`, or `scene` domains after edits; dashboards refresh from the UI.
