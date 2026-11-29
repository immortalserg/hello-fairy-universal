"""Redacted Home Assistant diagnostics for interoperability troubleshooting."""
from dataclasses import asdict

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .models import describe


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict:
    coordinator = entry.runtime_data
    snapshot = coordinator.data
    identity = snapshot.identity if snapshot else None
    return {
        "identity": asdict(identity) if identity else None,
        "model": asdict(describe(identity)),
        "status": asdict(snapshot.status) if snapshot and snapshot.status else None,
        "animation_speed": snapshot.speed if snapshot else None,
        "last_update_success": coordinator.last_update_success,
    }
