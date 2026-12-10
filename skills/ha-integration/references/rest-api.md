# REST/API & webhooks

Integrate external REST/cloud services into Home Assistant. Three patterns cover almost every case: **inbound webhooks**, **outbound REST calls**, and **RESTful sensor polling**.

## Inbound webhook (external system → HA)

Use a webhook-triggered automation so an external system can push events into Home Assistant. HA generates a unique URL; the external system POSTs to it.

```yaml
# automations.yaml
- id: "webhook_generic"
  alias: "Webhook from external system"
  trigger:
    - platform: webhook
      webhook_id: "my_unique_webhook_id"
  condition: []
  action:
    - service: notify.mobile_app_my_phone
      data:
        message: "Webhook fired: {{ trigger.json }}"
```

- The full URL is `https://<your-ha>/api/webhook/<webhook_id>`. Share only the path suffix as a secret.
- Payload arrives in `trigger.json` (JSON body) or `trigger.data` (form data).
- Document the endpoint and expected payload when you finish (see `SKILL.md` → "Document the result").

For a non-automation trigger, use a **RESTful command** instead (below) and call it from the webhook or directly.

## Outbound REST call (HA → external service)

Use a `rest_command` for on-demand calls, or `notify.rest` for a notifier. Configure under `rest_command:` (or `notify:` for `notify.rest`).

```yaml
# configuration.yaml
rest_command:
  notify_external:
    url: "https://api.example.com/v1/events"
    method: post
    headers:
      authorization: !secret external_api_token
      content-type: application/json
    payload: '{"event": "{{ event }}", "value": {{ value }}}'
    content_type: application/json
```

Call it from automations/scripts:

```yaml
action:
  - service: rest_command.notify_external
    data:
      event: "door_opened"
      value: 42
```

- **method**: `get`, `post`, `put`, `delete` (default `get`).
- **auth**: use `!secret` references to `secrets.yaml`; never inline a plaintext token.
- **payload**: a Jinja2-templated string or JSON.

## RESTful sensor (poll external API → HA sensors)

Poll an external API on a schedule and expose the response as sensors using a `rest` sensor.

```yaml
# configuration.yaml
rest:
  - resource: "https://api.example.com/v2/weather"
    method: get
    scan_interval: 300
    headers:
      authorization: !secret external_api_token
    sensor:
      - name: "External temperature"
        value_template: "{{ value_json.main.temp }}"
        unit_of_measurement: "°C"
        device_class: temperature
        json_attributes_path: "$.main"
        json_attributes:
          - humidity
          - pressure
```

- `value_template` maps a response field to the sensor value (Jinja2 over `value_json`).
- `json_attributes_path` + `json_attributes` expose extra fields as attributes.
- `scan_interval` is in seconds.

## Secrets and validation

- Store all API keys/tokens in `secrets.yaml` and reference with `!secret <name>` (or use `HA_TOKEN` for the API helper).
- Validate with `python3 scripts/validate_offline.py` offline, or `python3 scripts/ha.py check-config` when a live instance is reachable.
- After applying, reload (or restart) and confirm entities appear — see `references/validation.md`.
