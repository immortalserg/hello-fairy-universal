"""Scene navigation and explicit state refresh."""
from homeassistant.components.button import ButtonEntity
from homeassistant.const import EntityCategory
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .models import describe
from .protocol import preset_command


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([FairyButton(entry.runtime_data, action) for action in ("previous_effect", "next_effect", "refresh")])


class FairyButton(CoordinatorEntity, ButtonEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, action):
        super().__init__(coordinator)
        self.action = action
        self._attr_translation_key = action
        self._attr_unique_id = f"{coordinator.address}_{action}"
        self._attr_device_info = {"identifiers": {(DOMAIN, coordinator.address)}}
        self._attr_icon = {"previous_effect": "mdi:skip-previous", "next_effect": "mdi:skip-next", "refresh": "mdi:refresh"}[action]
        if action == "refresh":
            self._attr_entity_category = EntityCategory.DIAGNOSTIC

    @property
    def available(self):
        if self.action == "refresh":
            return True
        data = self.coordinator.data
        return bool(super().available and data and data.status and describe(data.identity).supports_curtain_presets)

    async def async_press(self):
        if self.action == "refresh":
            await self.coordinator.async_refresh()
            return
        if not self.available:
            return
        status = self.coordinator.data.status
        current = status.preset
        if current is None or not 1 <= current <= 58:
            target = 1 if self.action == "next_effect" else 58
        else:
            target = (current - 1 + (1 if self.action == "next_effect" else -1)) % 58 + 1
        await self.coordinator.command(preset_command(target, status.brightness if status.brightness is not None else 100))
