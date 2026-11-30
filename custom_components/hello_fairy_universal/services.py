"""Explicit experimental countdown service for verified curtain geometry."""
import voluptuous as vol
from homeassistant.exceptions import HomeAssistantError
from .const import DOMAIN
from .protocol import countdown_command, music_command
from .models import describe
from .pixels import Pattern, preview_frames

def async_register_services(hass):
    if hass.services.has_service(DOMAIN, "set_countdown"):
        return

    def get_coordinator(call):
        address = call.data["address"].upper()
        entry = next((e for e in hass.config_entries.async_entries(DOMAIN)
                      if str(e.data.get("address", "")).upper() == address), None)
        coordinator = getattr(entry, "runtime_data", None)
        data = coordinator.data if coordinator else None
        if not data or not coordinator.last_update_success or not describe(data.identity).supports_curtain_presets:
            raise HomeAssistantError("Compatible connected curtain required")
        return coordinator

    async def handle(call):
        coordinator = get_coordinator(call)
        await coordinator.command(countdown_command(call.data["seconds"], call.data["turn_on"]))

    hass.services.async_register(DOMAIN, "set_countdown", handle, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("seconds"): vol.All(int, vol.Range(min=1, max=86400)),
        vol.Required("turn_on"): bool,
        vol.Required("experimental_confirmation"): vol.All(bool, vol.In([True])),
    }))

    async def music(call):
        coordinator = get_coordinator(call)
        d = call.data
        await coordinator.command(music_command(d["mode"], d["auto"], d["sensitivity"], d["brightness"], d["hue"], d["saturation"]))

    hass.services.async_register(DOMAIN, "set_music", music, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("mode"): vol.All(int, vol.Range(min=0, max=15)),
        vol.Optional("auto", default=False): bool,
        vol.Optional("sensitivity", default=50): vol.All(int, vol.Range(min=0, max=100)),
        vol.Optional("brightness", default=100): vol.All(int, vol.Range(min=0, max=100)),
        vol.Optional("hue", default=0): vol.All(int, vol.Range(min=0, max=359)),
        vol.Optional("saturation", default=1000): vol.All(int, vol.Range(min=0, max=1000)),
        vol.Required("experimental_confirmation"): vol.All(bool, vol.In([True])),
    }))

    async def preview(call):
        coordinator = get_coordinator(call)
        if coordinator.data.identity.firmware != "4.7.2":
            raise HomeAssistantError("Test restricted to firmware 4.7.2")
        try:
            frames = preview_frames(Pattern.from_json({"width": 20, "height": 20, "pixels": call.data["pixels"]}), call.data["brightness"])
        except ValueError as exc:
            raise HomeAssistantError(str(exc)) from exc
        await coordinator.command(frames)

    hass.services.async_register(DOMAIN, "preview_image", preview, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("pixels"): vol.All([str], vol.Length(min=400, max=400)),
        vol.Optional("brightness", default=100): vol.All(int, vol.Range(min=1, max=100)),
        vol.Required("experimental_confirmation"): vol.All(bool, vol.In([True])),
    }))

    async def show_text(call):
        from .text_display import text_frames
        coordinator = get_coordinator(call)
        d = call.data
        try:
            frames = text_frames([bytes.fromhex(g) for g in d["glyphs"]], d["mode"], d["brightness"], d["speed"], d["foreground"], d["background"])
        except ValueError as exc:
            raise HomeAssistantError(str(exc)) from exc
        await coordinator.command(frames)

    hass.services.async_register(DOMAIN, "show_text", show_text, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("glyphs"): vol.All([str], vol.Length(min=1,max=32)),
        vol.Optional("mode",default=0): vol.All(int,vol.Range(min=0,max=5)),
        vol.Optional("brightness",default=100): vol.All(int,vol.Range(min=15,max=100)),
        vol.Optional("speed",default=50): vol.All(int,vol.Range(min=0,max=100)),
        vol.Optional("foreground",default=255): vol.All(int,vol.Range(min=0,max=255)),
        vol.Optional("background",default=254): vol.All(int,vol.Range(min=0,max=255)),
    }))

    async def select_image(call):
        from .catalog import scene_command
        coordinator = get_coordinator(call)
        if coordinator.data.identity.firmware != "4.7.2":
            raise HomeAssistantError("Catalog requires verified firmware 4.7.2")
        d = call.data
        try:
            raw = scene_command(d["effect"], d["speed"], d["direction"], d["brightness"], group=d["group"])
        except ValueError as exc:
            raise HomeAssistantError(str(exc)) from exc
        await coordinator.command(raw)

    hass.services.async_register(DOMAIN, "select_image", select_image, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Required("effect"): vol.All(int, vol.Range(min=1,max=28)),
        vol.Optional("group",default=1): vol.All(int, vol.Range(min=1,max=15)),
        vol.Optional("speed",default=50): vol.All(int,vol.Range(min=0,max=100)),
        vol.Optional("direction",default="fixed"): vol.In(["fixed","up","down","left","right","flash"]),
        vol.Optional("brightness",default=100): vol.All(int,vol.Range(min=15,max=100)),
    }))

    async def show_clock(call):
        from datetime import datetime, timezone
        from zoneinfo import ZoneInfoNotFoundError
        from .clock import clock_sync, clock_scene
        coordinator = get_coordinator(call)
        if coordinator.data.identity.firmware != "4.7.2":
            raise HomeAssistantError("Clock requires verified firmware 4.7.2")
        try:
            sync = clock_sync(datetime.now(timezone.utc), call.data.get("timezone") or hass.config.time_zone)
        except (ValueError, ZoneInfoNotFoundError) as exc:
            raise HomeAssistantError("Invalid time zone") from exc
        await coordinator.command(sync)
        await coordinator.command(clock_scene(call.data["brightness"]))

    hass.services.async_register(DOMAIN, "show_clock", show_clock, schema=vol.Schema({
        vol.Required("address"): str,
        vol.Optional("timezone"): str,
        vol.Optional("brightness", default=100): vol.All(int, vol.Range(min=15,max=100)),
    }))
