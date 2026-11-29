"""Home Assistant light entity for independently controlled BLE hardware."""
from __future__ import annotations

import colorsys

from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_EFFECT,
    ATTR_RGB_COLOR,
    ColorMode,
    LightEntity,
    LightEntityFeature,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import FairyCoordinator
from .models import describe, scene_name, scene_number
from .protocol import hsv_command, power_command, preset_command


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([FairyLight(entry.runtime_data, entry.data[CONF_NAME])])


class FairyLight(CoordinatorEntity[FairyCoordinator], LightEntity):
    _attr_supported_color_modes = {ColorMode.RGB}
    _attr_color_mode = ColorMode.RGB

    def __init__(self, coordinator: FairyCoordinator, name: str) -> None:
        super().__init__(coordinator)
        self._attr_name = name
        self._attr_unique_id = coordinator.address

    @property
    def device_info(self) -> DeviceInfo:
        identity = self.coordinator.data.identity if self.coordinator.data else None
        return DeviceInfo(
            identifiers={(DOMAIN, self.coordinator.address)},
            connections={("bluetooth", self.coordinator.address)},
            name=self._attr_name,
            manufacturer="Hello Fairy",
            model=describe(identity).label,
            sw_version=identity.firmware if identity else None,
        )

    @property
    def extra_state_attributes(self) -> dict:
        identity = self.coordinator.data.identity if self.coordinator.data else None
        if identity is None:
            return {}
        return {
            "model": describe(identity).label,
            "firmware": identity.firmware,
            "bluetooth_address": self.coordinator.address,
            "image_catalog_supported": identity.model_id == "25025" and identity.firmware == "4.7.2" and identity.columns == 20 and identity.rows == 20,
            "matrix_dimensions": f"{identity.columns}×{identity.rows}",
            "led_count": identity.led_count,
            "active_effect_number": self.coordinator.data.status.preset if self.coordinator.data.status else None,
            "controller_mode": self.coordinator.data.status.mode if self.coordinator.data.status else None,
        }

    @property
    def available(self) -> bool:
        return (
            super().available
            and self.coordinator.data is not None
            and self.coordinator.data.status is not None
        )

    @property
    def is_on(self) -> bool | None:
        status = self.coordinator.data.status if self.coordinator.data else None
        return status.on if status else None

    @property
    def brightness(self) -> int | None:
        status = self.coordinator.data.status if self.coordinator.data else None
        return round(status.brightness * 255 / 100) if status and status.brightness is not None else None

    @property
    def rgb_color(self) -> tuple[int, int, int] | None:
        status = self.coordinator.data.status if self.coordinator.data else None
        if status is None or status.hue is None or status.saturation is None:
            return None
        r, g, b = colorsys.hsv_to_rgb(
            status.hue / 360, status.saturation / 1000, 1
        )
        return round(r * 255), round(g * 255), round(b * 255)

    @property
    def supported_features(self) -> LightEntityFeature:
        identity = self.coordinator.data.identity if self.coordinator.data else None
        return (
            LightEntityFeature.EFFECT
            if describe(identity).supports_curtain_presets
            else LightEntityFeature(0)
        )

    @property
    def effect_list(self) -> list[str] | None:
        if not self.supported_features & LightEntityFeature.EFFECT:
            return None
        return [scene_name(index) for index in range(1, 59)]

    @property
    def effect(self) -> str | None:
        status = self.coordinator.data.status if self.coordinator.data else None
        if status and status.mode == 2 and status.preset and 1 <= status.preset <= 58:
            return scene_name(status.preset)
        return None

    async def async_turn_on(self, **kwargs) -> None:
        brightness = kwargs.get(ATTR_BRIGHTNESS)
        if brightness is None:
            current = self.coordinator.data.status if self.coordinator.data else None
            percent = current.brightness if current and current.brightness is not None else 100
        else:
            percent = round(brightness * 100 / 255)
        if ATTR_EFFECT in kwargs:
            index = scene_number(kwargs[ATTR_EFFECT])
            if index is None or not self.supported_features & LightEntityFeature.EFFECT:
                raise ValueError("Effect unsupported by this verified controller")
            raw = preset_command(index, percent)
        elif ATTR_RGB_COLOR in kwargs:
            red, green, blue = kwargs[ATTR_RGB_COLOR]
            hue, sat, _value = colorsys.rgb_to_hsv(red / 255, green / 255, blue / 255)
            raw = hsv_command(min(359, round(hue * 359)), round(sat * 1000), percent)
        elif brightness is not None:
            await self.coordinator.set_brightness(percent)
            return
        else:
            raw = power_command(True)
        await self.coordinator.command(raw)

    async def async_turn_off(self, **kwargs) -> None:
        await self.coordinator.command(power_command(False))
