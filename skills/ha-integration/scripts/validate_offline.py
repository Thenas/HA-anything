#!/usr/bin/env python3
"""Offline validation for Home Assistant configuration artifacts.

Parses YAML and checks Jinja2 template syntax inside string values. This is a
structural check only — it cannot catch Home Assistant schema or runtime errors.

Exit codes:
    0  all inputs are valid YAML and templates
    1  at least one input is invalid

Usage:
    python3 scripts/validate_offline.py <file> [<file> ...]
"""

from __future__ import annotations

import sys

import yaml

EXIT_OK = 0
EXIT_OK = 0
EXIT_ERR = 1

MAX_TEMPLATE_LEN = 2000


class HALoader(yaml.SafeLoader):
    """SafeLoader that tolerates Home Assistant custom YAML tags."""


def _construct_ha_tag(loader, tag_suffix, node):
    """Construct Home Assistant custom tags (!secret, !include, !env_var, ...).

    Offline validation only needs the document structure to parse; the tag's
    value is not resolved, so return the underlying scalar/sequence/mapping.
    """
    if isinstance(node, yaml.ScalarNode):
        return loader.construct_scalar(node)
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    if isinstance(node, yaml.MappingNode):
        return loader.construct_mapping(node)
    return None


HALoader.add_multi_constructor("!", _construct_ha_tag)


def check_template(text):
    """Return a list of error strings for a Jinja2 template string."""
    errors = []
    try:
        from jinja2 import Environment, TemplateSyntaxError
    except ImportError:  # pragma: no cover - jinja2 is normally available
        # Degraded mode: basic balanced-brace heuristic.
        if text.count("{{") != text.count("}}"):
            errors.append("unbalanced {{ }}")
        if text.count("{%") != text.count("%}"):
            errors.append("unbalanced {% %}")
        return errors

    env = Environment(autoescape=True)
    # Trim to a bounded size; huge templates aren't worth full parsing here.
    snippet = text if len(text) <= MAX_TEMPLATE_LEN else text[:MAX_TEMPLATE_LEN]
    try:
        env.parse(snippet)
    except TemplateSyntaxError as exc:
        errors.append(f"template syntax error at line {exc.lineno}: {exc.message}")
    return errors


def iter_templates(value, path="<root>"):
    """Yield (path, template_string) for every template found in a YAML value."""
    if isinstance(value, str):
        if "{{" in value or "{%" in value:
            yield path, value
    elif isinstance(value, dict):
        for key, child in value.items():
            yield from iter_templates(child, f"{path}.{key}")
    elif isinstance(value, list):
        for idx, child in enumerate(value):
            yield from iter_templates(child, f"{path}[{idx}]")


def validate_file(filename):
    """Validate one file. Return (errors, templates_checked)."""
    try:
        with open(filename, encoding="utf-8") as handle:
            data = HALoader(handle).get_single_data()
    except yaml.YAMLError as exc:
        return [f"YAML error: {exc}"], 0
    except OSError as exc:
        return [str(exc)], 0

    if data is None:
        return [], 0

    errors = []
    templates_checked = 0
    for path, template in iter_templates(data):
        templates_checked += 1
        for message in check_template(template):
            errors.append(f"{filename} {path}: {message}")
    return errors, templates_checked


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("usage: validate_offline.py <file> [<file> ...]", file=sys.stderr)
        return EXIT_ERR

    total_errors = 0
    for filename in argv:
        errors, templates = validate_file(filename)
        if errors:
            total_errors += len(errors)
            for message in errors:
                print(message, file=sys.stderr)
        else:
            print(f"ok: {filename} (valid YAML, {templates} template(s) checked)")

    if total_errors:
        print(f"{total_errors} error(s)", file=sys.stderr)
        return EXIT_ERR
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
