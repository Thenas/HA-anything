#!/usr/bin/env python3
"""Home Assistant REST API helper.

Wraps the Home Assistant REST API so an agent does not hand-roll HTTP calls and
so credentials stay in one place. Reads HA_URL / HA_TOKEN from the environment;
each can be overridden with --url / --token.

Usage:
    python3 scripts/ha.py --help
    python3 scripts/ha.py health
    python3 scripts/ha.py get-state <entity_id>
    python3 scripts/ha.py set-state <entity_id> <state> [--attributes JSON]
    python3 scripts/ha.py call-service <domain> <service> [--data JSON]
    python3 scripts/ha.py reload <domain>
    python3 scripts/ha.py check-config
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

EXIT_OK = 0
EXIT_ERR = 1


class HAError(Exception):
    """Raised for configuration or request failures."""


def env(name: str):
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else None


def _json_arg(text):
    if text is None:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise HAError(f"Invalid JSON: {text!r} ({exc})") from exc


def require_config(args) -> tuple[str, str]:
    url = args.url or env("HA_URL")
    token = args.token or env("HA_TOKEN")
    if not url or not token:
        raise HAError(
            "No Home Assistant instance configured.\n"
            "Set HA_URL and HA_TOKEN environment variables (long-lived access "
            "token), or pass --url / --token:\n"
            "  export HA_URL=http://homeassistant.local:8123\n"
            "  export HA_TOKEN=<long-lived access token>\n"
            "Without a reachable instance, proceed in offline mode."
        )
    url = url.rstrip("/")
    _validate_url(url)
    return url, token


def _validate_url(url):
    scheme = urlparse(url).scheme
    if scheme not in ("http", "https"):
        raise HAError(
            f"Unsupported URL scheme {scheme!r}; HA_URL must use http:// or https://"
        )


def request(method, path, url, token, payload=None):
    headers = {
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(  # noqa: S310 - URL scheme validated in require_config
        url + path, data=data, headers=headers, method=method
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:  # noqa: S310 - scheme validated in require_config
            body = resp.read().decode("utf-8")
            return resp.status, (json.loads(body) if body.strip() else None)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        raise HAError(f"HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise HAError(f"Could not reach {url}: {exc.reason}") from exc


def cmd_health(args):
    url, token = require_config(args)
    _status, info = request("GET", "/api/", url, token)
    print("connected:", url)
    print(json.dumps(info, indent=2))
    return EXIT_OK


def cmd_get_state(args):
    url, token = require_config(args)
    _status, state = request("GET", "/api/states/" + args.entity_id, url, token)
    print(json.dumps(state, indent=2))
    return EXIT_OK


def cmd_set_state(args):
    url, token = require_config(args)
    payload = {"state": args.state}
    attributes = _json_arg(args.attributes)
    if attributes is not None:
        payload["attributes"] = attributes
    _status, state = request(
        "POST", "/api/states/" + args.entity_id, url, token, payload
    )
    print(json.dumps(state, indent=2))
    return EXIT_OK


def cmd_call_service(args):
    url, token = require_config(args)
    payload = _json_arg(args.data)
    _status, result = request(
        "POST",
        f"/api/services/{args.domain}/{args.service}",
        url,
        token,
        payload,
    )
    if result:
        print(json.dumps(result, indent=2))
    return EXIT_OK


def cmd_reload(args):
    url, token = require_config(args)
    _status, result = request(
        "POST", f"/api/services/{args.domain}/reload", url, token
    )
    print(f"reload {args.domain}: ok")
    if result:
        print(json.dumps(result, indent=2))
    return EXIT_OK


def cmd_check_config(args):
    url, token = require_config(args)
    _status, result = request(
        "POST", "/api/config/core/check_config", url, token
    )
    print(json.dumps(result, indent=2))
    if isinstance(result, dict) and result.get("result") == "valid":
        return EXIT_OK
    return EXIT_ERR


def build_parser():
    parser = argparse.ArgumentParser(
        description="Home Assistant REST API helper (reads HA_URL / HA_TOKEN)."
    )
    parser.add_argument("--url", help="HA instance URL (overrides HA_URL)")
    parser.add_argument("--token", help="long-lived access token (overrides HA_TOKEN)")

    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("health", help="check instance health and version")

    p = sub.add_parser("get-state", help="get an entity state")
    p.add_argument("entity_id")

    p = sub.add_parser("set-state", help="set an entity state")
    p.add_argument("entity_id")
    p.add_argument("state")
    p.add_argument("--attributes", help="JSON object of attributes")

    p = sub.add_parser("call-service", help="call a service")
    p.add_argument("domain")
    p.add_argument("service")
    p.add_argument("--data", help="JSON service data payload")

    p = sub.add_parser("reload", help="reload a domain")
    p.add_argument("domain")

    sub.add_parser("check-config", help="run HA configuration check")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    handlers = {
        "health": cmd_health,
        "get-state": cmd_get_state,
        "set-state": cmd_set_state,
        "call-service": cmd_call_service,
        "reload": cmd_reload,
        "check-config": cmd_check_config,
    }
    try:
        return handlers[args.command](args)
    except HAError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERR


if __name__ == "__main__":
    sys.exit(main())
