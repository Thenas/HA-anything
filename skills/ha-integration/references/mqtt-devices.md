# MQTT & devices

Integrate MQTT devices and DIY sensors/actuators into Home Assistant. Covers MQTT discovery, manual YAML, and Zigbee/Matter/ESPHome adoption.

## Approach: discovery first, manual YAML as fallback

**Prefer MQTT discovery** whenever the device supports it — entities and device metadata are created automatically. **Fall back to manual YAML** only when the device cannot publish discovery.

| Device supports | Use |
| --- | --- |
| MQTT discovery (`homeassistant/...` topics) | Discovery payload |
| Raw MQTT topics only | Manual YAML (`mqtt:` section) |
| Zigbee / Matter / ESPHome firmware | Native integration (below) |

## MQTT discovery (preferred)

A device publishes a discovery payload to `<discovery_prefix>/<component>/<object_id>/config` (default prefix `homeassistant`). The payload tells HA what entity to create.

```json
{
  "name": "Office Temperature",
  "state_topic": "home/office/temperature",
  "unit_of_measurement": "°C",
  "device_class": "temperature",
  "unique_id": "office_temperature_01",
  "device": {
    "identifiers": ["office_multisensor_01"],
    "name": "Office Multisensor",
    "manufacturer": "DIY",
    "model": "ESP32-Multisensor"
  }
}
```

The entity is created with that device metadata, and updates arrive on `state_topic`.

## Manual YAML (fallback)

When discovery is unavailable, declare entities under `mqtt:` in `configuration.yaml`.

**Sensor** (device publishes a value to a topic):

```yaml
mqtt:
  sensor:
    - name: "Office Temperature"
      state_topic: "home/office/temperature"
      unit_of_measurement: "°C"
      device_class: temperature
      value_template: "{{ value_json.temperature }}"
      unique_id: "office_temperature_01"
```

**Switch** (device exposes a controllable actuator):

```yaml
mqtt:
  switch:
    - name: "Desk Lamp"
      state_topic: "home/desk_lamp/state"
      command_topic: "home/desk_lamp/set"
      payload_on: "ON"
      payload_off: "OFF"
      state_on: "ON"
      state_off: "OFF"
      optimistic: false
      unique_id: "desk_lamp_01"
```

Key points:

- `value_template` parses the incoming payload (JSON paths are common).
- `command_topic` + `payload_on`/`payload_off` define how HA controls the actuator.
- Give every entity a stable `unique_id` so it survives restarts and can be customized from the UI.

## Zigbee, Matter, and ESPHome

These devices use **native integrations**, not hand-written MQTT config. Reuse the device's existing onboarding flow:

- **Zigbee** → use the **Zigbee Home Automation (ZHA)** or **Zigbee2MQTT** integration to discover and adopt the device.
- **Matter** → use the **Matter** integration to commission the device.
- **ESPHome** → use the **ESPHome** integration to adopt the device and manage its firmware; entities come from its YAML configuration, not MQTT.

Do not hand-write low-level config for these — route to the native integration and its onboarding.

## Validation

- Validate MQTT YAML offline with `python3 scripts/validate_offline.py`, or `python3 scripts/ha.py check-config` when live.
- Confirm topic and payload correctness against the device's actual messages before completion.
- Reload the MQTT domain after a manual-YAML change: `python3 scripts/ha.py reload mqtt`.
