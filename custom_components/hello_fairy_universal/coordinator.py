"""State management for the independent Hello Fairy Universal integration."""
from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass
from datetime import timedelta

from bleak import BleakError
from homeassistant.components import bluetooth
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_ADDRESS
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN
from .models import describe
from .protocol import DeviceIdentity, LightStatus
from .transport import transact

_LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class Snapshot:
    identity: DeviceIdentity | None = None
    status: LightStatus | None = None
    speed: int | None = None
    mirror: bool | None = None
    remote: bool | None = None


class FairyCoordinator(DataUpdateCoordinator[Snapshot]):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}-{entry.entry_id}",
            update_interval=timedelta(seconds=30),
            config_entry=entry,
        )
        self.entry = entry
        self.address: str = entry.data[CONF_ADDRESS]
        self._lock = asyncio.Lock()
        self._identity: DeviceIdentity | None = None
        self._last_advertisement_refresh = 0.0

    def _check_ownership(self) -> None:
        for entry in self.hass.config_entries.async_entries("hello_fairy_ble"):
            owner = entry.data.get(CONF_ADDRESS) or entry.unique_id
            if isinstance(owner, str) and owner.upper() == self.address.upper():
                raise UpdateFailed(
                    "Another Hello Fairy integration owns this Bluetooth address"
                )

    def _device(self):
        return bluetooth.async_ble_device_from_address(
            self.hass, self.address, connectable=True
        )

    def _update_registry(self, identity: DeviceIdentity | None) -> None:
        if identity is None:
            return
        registry = dr.async_get(self.hass)
        found = registry.async_get_device(identifiers={(DOMAIN, self.address)})
        if found is None:
            return
        registry.async_update_device(
            found.id,
            model=describe(identity).label,
            sw_version=identity.firmware,
            hw_version=identity.model_id,
        )

    async def _exchange(self, write_command: bytes | tuple[bytes, ...] | None, *, brightness_percent: int | None = None) -> Snapshot:
        self._check_ownership()
        device = self._device()
        if device is None:
            raise UpdateFailed(
                "Bluetooth address not visible. Check the device and Bluetooth proxy."
            )
        try:
            identity, status, speed, mirror, remote = await transact(
                device, write_command=write_command, known_identity=self._identity, brightness_percent=brightness_percent
            )
        except (BleakError, OSError, TimeoutError, ConnectionError) as exc:
            raise UpdateFailed(f"Hello Fairy BLE communication failed: {exc}") from exc
        if identity is not None:
            self._identity = identity
        if status is None:
            raise UpdateFailed("No valid status response from the controller")
        self._update_registry(identity)
        return Snapshot(identity=self._identity, status=status, speed=speed, mirror=mirror, remote=remote)

    async def _async_update_data(self) -> Snapshot:
        async with self._lock:
            return await self._exchange(None)

    async def command(self, raw: bytes | tuple[bytes, ...]) -> None:
        async with self._lock:
            snapshot = await self._exchange(raw)
            self.async_set_updated_data(snapshot)

    async def set_brightness(self, percent: int) -> None:
        async with self._lock:
            snapshot = await self._exchange(None, brightness_percent=percent)
            self.async_set_updated_data(snapshot)

    def on_advertisement(self, _info, _change) -> None:
        now = asyncio.get_running_loop().time()
        if self._lock.locked() or now - self._last_advertisement_refresh < 30:
            return
        self._last_advertisement_refresh = now
        self.hass.async_create_task(self.async_request_refresh())
