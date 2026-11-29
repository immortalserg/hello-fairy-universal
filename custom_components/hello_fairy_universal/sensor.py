"""Device identification and capability sensors."""
from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import FairyCoordinator
from .models import describe


_FIELDS = (
    ("model_id", "Model ID", "mdi:identifier"),
    ("device_family", "Device type", "mdi:led-strip-variant"),
    ("firmware", "Firmware", "mdi:chip"),
    ("led_count", "LED count", "mdi:led-on"),
    ("matrix", "Matrix dimensions", "mdi:grid"),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(
        [FairyMetadataSensor(entry.runtime_data, key, title, icon) for key, title, icon in _FIELDS]
    )


class FairyMetadataSensor(CoordinatorEntity[FairyCoordinator], SensorEntity):
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator: FairyCoordinator, key: str, title: str, icon: str) -> None:
        super().__init__(coordinator)
        self.key = key
        self._attr_name = title
        self._attr_unique_id = f"{coordinator.address}_{key}"
        self._attr_icon = icon
        self._attr_device_info = {"identifiers": {(DOMAIN, coordinator.address)}}

    @property
    def available(self) -> bool:
        return (
            super().available
            and self.coordinator.data is not None
            and self.coordinator.data.identity is not None
        )

    @property
    def native_value(self) -> str | int | None:
        identity = self.coordinator.data.identity if self.coordinator.data else None
        if identity is None:
            return None
        if self.key == "model_id":
            return identity.model_id
        if self.key == "device_family":
            return describe(identity).family
        if self.key == "firmware":
            return identity.firmware
        if self.key == "led_count":
            return identity.led_count
        if self.key == "matrix":
            return f"{identity.columns}×{identity.rows}" if identity.columns and identity.rows else "Not reported"
        return None
