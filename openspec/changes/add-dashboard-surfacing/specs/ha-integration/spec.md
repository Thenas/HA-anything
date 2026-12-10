# Spec Delta

## ADDED Requirements

### Requirement: Surface the result on a dashboard

After an integration exposes entities in Home Assistant, the agent SHALL offer to surface them on a Lovelace dashboard and, when the user accepts, SHALL add them using the current dashboard mechanism (the WebSocket `lovelace/*` commands), honoring the `sections` view structure.

#### Scenario: Live instance and user accepts

- **WHEN** new entities are confirmed live and the user accepts surfacing them
- **THEN** the agent reads the available dashboards, creates a new dashboard or adds cards to an existing one, places cards in the correct section structure, and verifies the dashboard shows the entities

#### Scenario: User declines

- **WHEN** the user declines to surface the entities
- **THEN** the agent leaves all dashboards unchanged

#### Scenario: No live instance

- **WHEN** no live Home Assistant instance is reachable
- **THEN** the agent produces the card and view configuration as an artifact and marks the live dashboard edit as unverified

### Requirement: Preserve existing dashboard content

When adding cards to an existing dashboard, the agent SHALL NOT remove or alter unrelated views or cards, and SHALL save the complete dashboard configuration only after re-reading its current state.

#### Scenario: Adding to a populated dashboard

- **WHEN** the agent adds a card to a dashboard that already has other views or cards
- **THEN** the existing views and cards remain present and unchanged in the saved configuration

#### Scenario: Save is verified

- **WHEN** the agent saves a dashboard configuration
- **THEN** the agent re-reads the dashboard and confirms the intended change is present and no other content was lost
