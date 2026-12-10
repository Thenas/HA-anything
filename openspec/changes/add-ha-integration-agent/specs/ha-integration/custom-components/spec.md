# Spec Delta

## Purpose

Enables an agent to author Python custom components for Home Assistant, including scaffolding, configuration flow, platforms, and entities.

## ADDED Requirements

### Requirement: Scaffold a custom component

The agent SHALL create a minimal, loadable custom component with the required `manifest.json`, `__init__.py`, and `const.py` files, placed under `custom_components/<domain>/`.

#### Scenario: New custom component requested

- **WHEN** a user asks for a new custom component for a given domain
- **THEN** the agent creates the component directory with a valid manifest and minimal loadable source

### Requirement: Define platforms and entities

The agent SHALL implement the platforms and entities the component exposes (sensor, switch, or similar), registering them with the correct entity base classes and unique IDs.

#### Scenario: Component exposes a sensor

- **WHEN** the component must expose sensor entities
- **THEN** the agent implements the sensor platform and entity class with a stable unique ID

### Requirement: Provide configuration flow

The agent SHALL provide a config-flow so the component can be configured from the Home Assistant UI, including schema, options, and error handling, unless the component is deliberately YAML-only.

#### Scenario: Component configured from the UI

- **WHEN** the component should be configurable from the Home Assistant UI
- **THEN** the agent implements `config_flow.py` with a form schema and options handling

### Requirement: Comply with HACS layout

The agent SHALL structure the component so it is installable via HACS, including any required metadata, versioning, and repository layout.

#### Scenario: Component distributed via HACS

- **WHEN** the component is intended for HACS distribution
- **THEN** the agent ensures the repository layout and metadata meet HACS requirements

### Requirement: Validate the custom component

The agent SHALL run Home Assistant's configuration check and any available lint or import checks against the component and report and fix errors before completion.

#### Scenario: Component fails to load

- **WHEN** the component raises an import or configuration error
- **THEN** the agent reports the error and corrects the component source
