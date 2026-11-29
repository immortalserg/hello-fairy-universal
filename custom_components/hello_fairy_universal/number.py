"""Numeric scene selection for positively identified curtain hardware."""
from __future__ import annotations

from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import FairyCoordinator
from .models import describe
from .protocol import preset_command, speed_command


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([CurtainPreset(entry.runtime_data), SceneSpeed(entry.runtime_data)])


class CurtainPreset(CoordinatorEntity[FairyCoordinator], NumberEntity):
    _attr_name = "Effect number"
    _attr_native_min_value = 1
    _attr_native_max_value = 58
    _attr_native_step = 1
    _attr_mode = NumberMode.BOX
    _attr_icon = "mdi:creation"
    _attr_entity_category = None

    def __init__(self, coordinator: FairyCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.address}_effect_number"
        self._attr_device_info = {
            "identifiers": {("hello_fairy_universal", coordinator.address)}
        }

    @property
    def available(self) -> bool:
        identity = self.coordinator.data.identity if self.coordinator.data else None
        return (
            super().available
            and describe(identity).supports_curtain_presets
            and self.coordinator.data.status is not None
        )

    @property
    def native_value(self) -> float | None:
        status = self.coordinator.data.status if self.coordinator.data else None
        return float(status.preset) if status and status.preset is not None else None

    async def async_set_native_value(self, value: float) -> None:
        number = int(value)
        if number != value or not 1 <= number <= 58:
            raise ValueError("Effect number must be an integer from 1 to 58")
        if not self.available:
            raise ValueError("Curtain controller has not been positively identified")
        status = self.coordinator.data.status
        brightness = status.brightness if status and status.brightness is not None else 100
        await self.coordinator.command(preset_command(number, brightness))


class SceneSpeed(CoordinatorEntity[FairyCoordinator], NumberEntity):
    _attr_name = "Animation speed"
    _attr_native_min_value = 0
    _attr_native_max_value = 100
    _attr_native_step = 1
    _attr_native_unit_of_measurement = "%"
    _attr_mode = NumberMode.SLIDER
    _attr_icon = "mdi:speedometer"

    def __init__(self, coordinator: FairyCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.address}_animation_speed"
        self._attr_device_info = {"identifiers": {("hello_fairy_universal", coordinator.address)}}

    @property
    def available(self) -> bool:
        return super().available and self.coordinator.data is not None and self.coordinator.data.speed is not None

    @property
    def native_value(self) -> int | None:
        return self.coordinator.data.speed if self.coordinator.data else None

    async def async_set_native_value(self, value: float) -> None:
        if not self.available or not 0 <= value <= 100 or int(value) != value:
            raise ValueError("Speed unavailable or invalid")
        await self.coordinator.command(speed_command(int(value)))
