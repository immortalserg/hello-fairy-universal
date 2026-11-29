"""Explicit experimental countdown service for verified curtain geometry."""
import voluptuous as vol
from homeassistant.exceptions import HomeAssistantError
from .const import DOMAIN
from .protocol import countdown_command
from .models import describe

def async_register_services(hass):
    if hass.services.has_service(DOMAIN, "set_countdown"):
        return

    async def handle(call):
        address = call.data["address"].upper()
        entry = next((e for e in hass.config_entries.async_entries(DOMAIN)
                      if str(e.data.get("address", "")).upper() == address), None)
        coordinator = getattr(entry, "runtime_data", None)
        data = coordinator.data if coordinator else None
        if not data or not coordinator.last_update_success or not describe(data.identity).supports_curtain_presets:
            raise HomeAssistantError("Compatible connected curtain required")
        await coordinator.command(countdown_command(call.data["seconds"], call.data["turn_on"]))

    hass.services.async_register(DOMAIN, "set_countdown", handle, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("seconds"): vol.All(int, vol.Range(min=1, max=86400)),
        vol.Required("turn_on"): bool,
        vol.Required("experimental_confirmation"): vol.All(bool, vol.In([True])),
    }))
