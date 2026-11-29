"""Controller-backed settings verified on 25025 firmware 4.7.2."""
from homeassistant.components.switch import SwitchEntity
from homeassistant.const import EntityCategory
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .protocol import setting_command
from .models import describe


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([
        HardwareSwitch(entry.runtime_data, "mirror", "Mirror display", 0xE0, "mdi:flip-horizontal"),
        HardwareSwitch(entry.runtime_data, "remote", "Remote control", 0x0F, "mdi:remote"),
    ])


class HardwareSwitch(CoordinatorEntity, SwitchEntity):
    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, coordinator, field, name, command, icon):
        super().__init__(coordinator)
        self.field = field
        self.command_id = command
        self._attr_name = name
        self._attr_icon = icon
        self._attr_unique_id = f"{coordinator.address}_{field}"
        self._attr_device_info = {"identifiers": {("hello_fairy_universal", coordinator.address)}}

    @property
    def is_on(self):
        return getattr(self.coordinator.data, self.field, None)

    @property
    def available(self):
        data = self.coordinator.data
        return bool(super().available and data and describe(data.identity).supports_curtain_presets
                    and data.identity.firmware == "4.7.2" and self.is_on is not None)

    async def _set(self, enabled):
        if not self.available:
            raise ValueError("Hardware setting unavailable")
        await self.coordinator.command(setting_command(self.command_id, enabled))

    async def async_turn_on(self, **kwargs):
        await self._set(True)

    async def async_turn_off(self, **kwargs):
        await self._set(False)
