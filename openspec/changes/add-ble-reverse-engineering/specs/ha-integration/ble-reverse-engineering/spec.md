# Spec Delta

## Purpose

Enables an agent to integrate a proprietary BLE device by recovering its undocumented protocol and authoring a custom Home Assistant integration that reproduces it.

## ADDED Requirements

### Requirement: Enumerate GATT services and characteristics

The agent SHALL enumerate a BLE device's GATT services and characteristics and record which of them support read, write, and notify operations.

#### Scenario: Device is reachable

- **WHEN** a BLE device with an undocumented protocol is reachable from the agent's host
- **THEN** the agent enumerates its GATT services and characteristics and records the operations each characteristic supports

#### Scenario: Device requires connection to enumerate

- **WHEN** characteristics are only visible after connecting and pairing
- **THEN** the agent connects to the device and re-enumerates before proceeding

### Requirement: Determine the connection handshake

The agent SHALL determine the connection handshake — the writes an app sends after connecting to unlock data — from captured traffic or recovered app logic.

#### Scenario: Device publishes only after a handshake

- **WHEN** a device does not publish readings until the companion app performs a handshake
- **THEN** the agent records the handshake as the sequence of service, characteristic, and payload writes that unlock data

#### Scenario: Payload is encoded

- **WHEN** the handshake or readings use a non-obvious encoding
- **THEN** the agent records the encoding so the reproduced protocol produces the same bytes

### Requirement: Prefer passive capture and surface legal caveats

The agent SHALL prefer passive BLE traffic capture over decompiling the companion app, and SHALL surface the legal and terms-of-service caveats of reverse-engineering before decompiling an app.

#### Scenario: Passive capture is sufficient

- **WHEN** the handshake can be recovered from captured BLE traffic (an HCI snoop log or a sniffer)
- **THEN** the agent recovers the handshake from traffic and does not decompile the companion app

#### Scenario: App decompilation is required

- **WHEN** the handshake cannot be recovered from traffic alone
- **THEN** the agent states the legal and terms-of-service caveats and only then decompiles the app to recover the handshake

### Requirement: Reproduce the handshake in a standalone script

The agent SHALL reproduce the recovered handshake in a standalone BLE script to confirm it yields the expected data before authoring a component.

#### Scenario: Handshake reproduced

- **WHEN** the recovered handshake is replayed against the device
- **THEN** the agent observes the expected readings and confirms the protocol is correct

### Requirement: Author a custom component using HA Bluetooth integration

The agent SHALL port the confirmed protocol into a Home Assistant custom component that uses Home Assistant's native Bluetooth integration.

#### Scenario: Component authored

- **WHEN** the protocol is confirmed
- **THEN** the agent creates a loadable custom component under `custom_components/<domain>/` that exposes the device's entities

### Requirement: Validate and document the integration

The agent SHALL validate the component and document the recovered protocol, exposed entities, and verification and rollback steps.

#### Scenario: Integration validated

- **WHEN** the component is written
- **THEN** the agent runs Home Assistant's configuration check, confirms the entity appears, and reports the protocol, entities, and rollback steps
