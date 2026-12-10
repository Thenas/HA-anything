"""The Example integration."""

from __future__ import annotations

import logging

from homeassistant.core import HomeAssistant  # type: ignore[reportMissingImports]

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up the Example integration from configuration.yaml."""
    hass.data.setdefault(DOMAIN, {})
    return True
