"""Bluetooth and manual-address configuration for Hello Fairy Universal."""
from __future__ import annotations

import re

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.components import bluetooth
from homeassistant.const import CONF_ADDRESS, CONF_NAME
from homeassistant.data_entry_flow import FlowResult

from .const import DOMAIN
from .discovery import matches

_ADDRESS = re.compile(r"^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")


class HelloFairyUniversalFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Configure an independently controlled Bluetooth light."""

    VERSION = 1

    def __init__(self) -> None:
        self._candidate_address: str | None = None
        self._candidate_name = "Hello Fairy"

    def _original_has_address(self, address: str) -> bool:
        """Avoid concurrent connections with the original integration."""
        for entry in self.hass.config_entries.async_entries("hello_fairy_ble"):
            stored = entry.data.get(CONF_ADDRESS) or entry.unique_id
            if isinstance(stored, str) and stored.upper() == address:
                return True
        return False

    async def async_step_bluetooth(
        self, discovery_info: bluetooth.BluetoothServiceInfoBleak
    ) -> FlowResult:
        if not matches(
            discovery_info.name,
            discovery_info.address,
            list(discovery_info.service_uuids),
        ):
            return self.async_abort(reason="not_supported")
        self._candidate_address = discovery_info.address.upper()
        self._candidate_name = discovery_info.name or "Hello Fairy"
        await self.async_set_unique_id(self._candidate_address)
        self._abort_if_unique_id_configured()
        if self._original_has_address(self._candidate_address):
            return self.async_abort(reason="already_configured_elsewhere")
        return await self.async_step_bluetooth_confirm()

    async def async_step_bluetooth_confirm(
        self, user_input: dict | None = None
    ) -> FlowResult:
        if user_input is not None:
            return self.async_create_entry(
                title=self._candidate_name,
                data={
                    CONF_ADDRESS: self._candidate_address,
                    CONF_NAME: self._candidate_name,
                },
            )
        return self.async_show_form(step_id="bluetooth_confirm")

    async def async_step_user(self, user_input: dict | None = None) -> FlowResult:
        return self.async_show_menu(step_id="user", menu_options=["discover", "manual"])

    async def async_step_discover(self, user_input: dict | None = None) -> FlowResult:
        configured = {
            str(entry.data.get(CONF_ADDRESS) or entry.unique_id or "").upper()
            for entry in self.hass.config_entries.async_entries(DOMAIN)
        }
        candidates = {}
        for info in bluetooth.async_discovered_service_info(self.hass, connectable=True):
            address = info.address.upper()
            if address in configured or self._original_has_address(address):
                continue
            if not matches(info.name, address, list(info.service_uuids)):
                continue
            previous = candidates.get(address)
            if previous is None or info.rssi > previous.rssi:
                candidates[address] = info
        if user_input is not None:
            address = user_input[CONF_ADDRESS]
            if address == "manual":
                return await self.async_step_manual()
            if address == "rescan":
                return await self.async_step_discover()
            if address in candidates:
                info = candidates[address]
                await self.async_set_unique_id(address)
                self._abort_if_unique_id_configured()
                if self._original_has_address(address):
                    return self.async_abort(reason="already_configured_elsewhere")
                name = info.name if info.name and info.name.upper() != address else f"Hello Fairy {address}"
                return self.async_create_entry(
                    title=name, data={CONF_ADDRESS: address, CONF_NAME: name}
                )
        options = {}
        for address, info in sorted(candidates.items(), key=lambda item: item[1].rssi, reverse=True):
            name = info.name if info.name and info.name.upper() != address else "Hello Fairy"
            options[address] = f"{name} — {address} ({info.rssi} dBm)"
        options["rescan"] = "↻ " + ("Обновить список" if self.hass.config.language == "ru" else "Refresh list")
        options["manual"] = "Ввести адрес вручную" if self.hass.config.language == "ru" else "Enter address manually"
        return self.async_show_form(
            step_id="discover",
            data_schema=vol.Schema({vol.Required(CONF_ADDRESS): vol.In(options)}),
            errors={"base": "device_disappeared"} if user_input is not None else {},
        )

    async def async_step_manual(self, user_input: dict | None = None) -> FlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            address = str(user_input[CONF_ADDRESS]).strip().upper()
            if not _ADDRESS.fullmatch(address):
                errors["base"] = "invalid_address"
            else:
                await self.async_set_unique_id(address)
                self._abort_if_unique_id_configured()
                if self._original_has_address(address):
                    return self.async_abort(reason="already_configured_elsewhere")
                return self.async_create_entry(
                    title=user_input[CONF_NAME].strip() or "Hello Fairy",
                    data={
                        CONF_ADDRESS: address,
                        CONF_NAME: user_input[CONF_NAME].strip() or "Hello Fairy",
                    },
                )
        return self.async_show_form(
            step_id="manual",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_ADDRESS): str,
                    vol.Optional(CONF_NAME, default="Hello Fairy"): str,
                }
            ),
            errors=errors,
        )
