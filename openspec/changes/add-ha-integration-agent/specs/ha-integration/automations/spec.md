# Spec Delta

## Purpose

Enables an agent to author Home Assistant automations, scripts, templates, scenes, and dashboards.

## ADDED Requirements

### Requirement: Author an automation

The agent SHALL create a valid automation with a trigger, condition (if any), and action, using the current configuration format, and register it so it is active.

#### Scenario: User describes a trigger-action pair

- **WHEN** a user describes a trigger and desired action
- **THEN** the agent creates the automation with the correct trigger, condition, and action structure

### Requirement: Author a script or scene

The agent SHALL create reusable scripts and scenes with the correct action or entity-state structure, and expose them as services or UI actions.

#### Scenario: Reusable action sequence needed

- **WHEN** a user wants a reusable sequence of actions
- **THEN** the agent creates a script that can be invoked as a service

### Requirement: Author a template

The agent SHALL write templates that evaluate correctly for the given entities, using the correct template syntax and producing the expected value, with sensible fallbacks.

#### Scenario: Derived value from entity state

- **WHEN** a user needs a value derived from one or more entity states
- **THEN** the agent writes a template that evaluates to the expected value with a fallback when the entity is unavailable

### Requirement: Author a dashboard view

The agent SHALL create or update a Lovelace dashboard view or card that references the correct entities and renders as requested.

#### Scenario: New dashboard card requested

- **WHEN** a user requests a dashboard card for specific entities
- **THEN** the agent creates the card referencing those entities with a valid card type and configuration

### Requirement: Validate automation and template changes

The agent SHALL validate automations, scripts, and templates against the Home Assistant schema and render templates for syntax errors before completion.

#### Scenario: Template syntax error

- **WHEN** a template contains invalid syntax
- **THEN** the agent reports the error and corrects the template
