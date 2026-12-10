# Spec Delta

## Purpose

Enables an agent to integrate external REST APIs and webhooks into Home Assistant, both as inbound triggers and outbound calls.

## ADDED Requirements

### Requirement: Integrate an inbound webhook

The agent SHALL configure an inbound webhook so that an external system can trigger Home Assistant, using either the built-in webhook trigger or a RESTful command, and SHALL document the resulting endpoint and expected payload.

#### Scenario: External system needs to notify Home Assistant

- **WHEN** an external system must push events into Home Assistant
- **THEN** the agent creates a webhook-triggered automation and reports the webhook URL and payload format

### Requirement: Integrate an outbound REST call

The agent SHALL configure Home Assistant to call an external REST endpoint for a given trigger, including method, URL, headers, authentication, and payload, using a RESTful command or notify service as appropriate.

#### Scenario: Home Assistant must call an external service

- **WHEN** a change in Home Assistant must invoke an external REST service
- **THEN** the agent creates the REST command or notify configuration with the correct method, URL, headers, and body

### Requirement: Poll an external API

The agent SHALL configure periodic polling of an external REST API so its data is exposed as Home Assistant sensors, using RESTful sensors or an appropriate equivalent.

#### Scenario: External API exposes data as sensors

- **WHEN** a user wants data from an external API exposed as sensors
- **THEN** the agent creates RESTful sensor configuration mapping response fields to entity attributes and values

### Requirement: Handle authentication and secrets

The agent SHALL store credentials in `secrets.yaml` (or an equivalent secrets mechanism) and reference them, never writing plaintext tokens into integration configuration.

#### Scenario: External API requires a token

- **WHEN** the integration requires an API key or token
- **THEN** the agent stores the secret in `secrets.yaml` and references it from the configuration

### Requirement: Validate REST integration changes

The agent SHALL validate any REST/webhook configuration it writes against the Home Assistant schema and report configuration errors before considering the integration complete.

#### Scenario: Malformed REST configuration

- **WHEN** the agent writes REST configuration that fails schema validation
- **THEN** the agent reports the validation error and corrects it
