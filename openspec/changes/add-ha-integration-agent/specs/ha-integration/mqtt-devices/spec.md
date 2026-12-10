# Spec Delta

## Purpose

Enables an agent to integrate MQTT devices and DIY sensors/actuators into Home Assistant, including MQTT discovery, Zigbee/Matter, and ESPHome devices.

## ADDED Requirements

### Requirement: Integrate an MQTT device

The agent SHALL add an MQTT device to Home Assistant by writing the appropriate MQTT integration configuration (discovery payload or YAML) that exposes its sensors, switches, or other entities.

#### Scenario: MQTT sensor publishes to a topic

- **WHEN** a device publishes sensor values to an MQTT topic
- **THEN** the agent creates MQTT sensor configuration subscribing to that topic with the correct value template and device metadata

#### Scenario: MQTT actuator must be controlled

- **WHEN** a device exposes a controllable actuator over MQTT
- **THEN** the agent creates the matching switch, light, or cover configuration with the correct command topic and payload

### Requirement: Use MQTT discovery

The agent SHALL prefer Home Assistant MQTT discovery where the device supports it, so devices are auto-discovered with entities and device metadata, falling back to manual YAML when discovery is unavailable.

#### Scenario: Device supports discovery

- **WHEN** a device supports MQTT discovery
- **THEN** the agent produces a discovery payload that auto-creates the entities and device record

### Requirement: Integrate Zigbee, Matter, or ESPHome devices

The agent SHALL integrate Zigbee, Matter, or ESPHome devices through their native integrations, reusing the device's existing onboarding flow and firmware rather than hand-writing low-level configuration.

#### Scenario: ESPHome device

- **WHEN** a device runs ESPHome firmware
- **THEN** the agent uses the ESPHome integration to adopt the device and expose its entities

### Requirement: Validate MQTT integration changes

The agent SHALL validate MQTT configuration it writes against the Home Assistant schema and confirm topic and payload correctness before completion.

#### Scenario: Invalid MQTT configuration

- **WHEN** MQTT configuration fails schema validation
- **THEN** the agent reports the error and corrects the configuration
