"""Sensor platform for the Example integration."""

from __future__ import annotations

from homeassistant.components.sensor import SensorEntity  # type: ignore[reportMissingImports]
from homeassistant.core import HomeAssistant  # type: ignore[reportMissingImports]
from homeassistant.helpers.entity_platform import AddEntitiesCallback  # type: ignore[reportMissingImports]
from homeassistant.helpers.typing import ConfigType, DiscoveryInfoType  # type: ignore[reportMissingImports]


async def async_setup_platform(
    hass: HomeAssistant,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Set up the sensor platform from configuration.yaml."""
    async_add_entities([ExampleSensor()])


class ExampleSensor(SensorEntity):
    """Example sensor."""

    _attr_name = "Example Sensor"
    _attr_unique_id = "example_sensor"

    @property
    def native_value(self) -> str:
        """Return the state of the sensor."""
        return "hello"
