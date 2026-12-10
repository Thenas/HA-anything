# Spec Delta

## Purpose

Provides an agent the core capability to reach a locally-accessible Home Assistant instance, choose the correct integration approach, and apply and validate changes safely.

## ADDED Requirements

### Requirement: Connect to a local Home Assistant instance

The agent SHALL determine how to reach the Home Assistant instance from, in order of precedence: an explicit URL and long-lived access token supplied for the task, the `HA_URL`/`HA_TOKEN` environment variables, and a discoverable local configuration directory. When connection succeeds it SHALL verify access by reading the API health endpoint or the configuration directory contents.

#### Scenario: Token environment variables are set

- **WHEN** `HA_URL` and `HA_TOKEN` environment variables are present
- **THEN** the agent connects to that instance using those credentials and verifies access

#### Scenario: Local configuration directory is discoverable

- **WHEN** no URL/token is supplied but a local Home Assistant configuration directory is found
- **THEN** the agent targets that configuration directory for file-based integrations and validation

#### Scenario: No instance is reachable

- **WHEN** no connection information and no configuration directory are found
- **THEN** the agent reports that no live instance is available and proceeds in offline mode

### Requirement: Select the correct integration approach

Given a user's integration goal, the agent SHALL classify it into exactly one integration surface — REST/API & webhooks, MQTT & devices, custom component, or automations & dashboard — and route the work to the matching capability.

#### Scenario: External REST service

- **WHEN** the goal is to integrate an external REST or cloud service
- **THEN** the agent routes to the REST/API & webhooks capability

#### Scenario: MQTT or DIY device

- **WHEN** the goal is to integrate an MQTT device or a DIY sensor/actuator
- **THEN** the agent routes to the MQTT & devices capability

#### Scenario: Ambiguous goal

- **WHEN** the goal could be met by more than one surface
- **THEN** the agent asks which surface the user prefers before proceeding

### Requirement: Prefer existing solutions

Before authoring a custom component or hand-written configuration, the agent SHALL determine whether an official Home Assistant integration, a HACS-maintained custom component, or a community blueprint already satisfies the goal, and SHALL prefer the existing solution when one fits.

#### Scenario: Official integration exists

- **WHEN** the goal matches an official Home Assistant integration
- **THEN** the agent uses that integration instead of authoring custom configuration

#### Scenario: HACS component exists

- **WHEN** a maintained HACS custom component satisfies the goal
- **THEN** the agent uses that component rather than authoring a new one

#### Scenario: Community blueprint exists

- **WHEN** a common automation is already available as a blueprint
- **THEN** the agent uses the blueprint rather than hand-writing the automation

#### Scenario: No existing solution fits

- **WHEN** no official integration, HACS component, or blueprint satisfies the goal
- **THEN** the agent proceeds to author custom configuration or a custom component

### Requirement: Apply changes safely

Before modifying any live configuration, the agent SHALL back up the files it intends to change. After applying a change it SHALL validate the result and restore the backup if validation fails.

#### Scenario: Validation fails after a change

- **WHEN** a change is applied and subsequent validation reports an error
- **THEN** the agent restores the backed-up files and reports the validation error

#### Scenario: Validation succeeds after a change

- **WHEN** a change is applied and validation passes
- **THEN** the agent reloads the affected domain and confirms the change is live

### Requirement: Work in offline mode

When no live instance is reachable, the agent SHALL still produce the required artifacts (configuration, templates, or component source) and validate them using offline checks, and SHALL mark any step that requires a live instance as unverified.

#### Scenario: Offline integration request

- **WHEN** a user requests an integration while no live instance is reachable
- **THEN** the agent generates the artifacts, applies offline validation, and clearly lists the live steps that remain unverified

### Requirement: Document the result

After completing an integration, the agent SHALL summarize what was added or changed, which files were modified, which entities or integrations are exposed, and how to verify and roll back the change.

#### Scenario: Integration completed

- **WHEN** an integration is applied successfully
- **THEN** the agent reports the changed files, the exposed entities or integration, and the verification and rollback steps
