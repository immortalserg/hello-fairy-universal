"""Hello Fairy Universal: independently implemented BLE integration."""
from __future__ import annotations

from homeassistant.components import bluetooth
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_ADDRESS, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady

from .const import DOMAIN
from .coordinator import FairyCoordinator
from .frontend import async_register_card
from .services import async_register_services

PLATFORMS = [Platform.LIGHT, Platform.SENSOR, Platform.NUMBER, Platform.BUTTON, Platform.SWITCH]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    address = entry.data[CONF_ADDRESS].upper()
    for original in hass.config_entries.async_entries("hello_fairy_ble"):
        stored = original.data.get(CONF_ADDRESS) or original.unique_id
        if isinstance(stored, str) and stored.upper() == address:
            raise ConfigEntryNotReady(
                "The original Hello Fairy integration already manages this device"
            )
    await async_register_card(hass)
    async_register_services(hass)
    coordinator = FairyCoordinator(hass, entry)
    entry.runtime_data = coordinator
    entry.async_on_unload(
        bluetooth.async_register_callback(
            hass,
            coordinator.on_advertisement,
            bluetooth.BluetoothCallbackMatcher(address=address, connectable=True),
            bluetooth.BluetoothScanningMode.PASSIVE,
        )
    )
    # Register entities even when a device is powered off during startup.
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    await coordinator.async_refresh()
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    if await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        if not any(
            other.entry_id != entry.entry_id and other.state.value == "loaded"
            for other in hass.config_entries.async_entries(DOMAIN)
        ):
            hass.services.async_remove(DOMAIN, "set_countdown")
            hass.services.async_remove(DOMAIN, "set_music")
            hass.services.async_remove(DOMAIN, "preview_image")
            hass.services.async_remove(DOMAIN, "show_text")
            hass.services.async_remove(DOMAIN, "select_image")
            hass.services.async_remove(DOMAIN, "show_clock")
        return True
    return False
