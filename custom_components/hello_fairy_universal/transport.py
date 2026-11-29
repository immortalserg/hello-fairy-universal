"""Minimal serialized Bluetooth transaction transport.

One connection per transaction prevents stale device handles and accidental
parallel writes through a Bluetooth proxy. Never retry an uncertain write.
"""
from __future__ import annotations

import asyncio
import logging
from collections.abc import Callable

from bleak import BleakClient
from bleak.backends.device import BLEDevice
from bleak_retry_connector import establish_connection

from .models import describe
from .const import NOTIFY_UUID, WRITE_UUID
from .protocol import (
    DeviceIdentity,
    FrameDecoder,
    LightStatus,
    packet,
    parse_identity,
    parse_status,
    parse_speed,
    speed_command,
    validate,
    brightness_command,
    setting_command,
    parse_setting,
)


_LOGGER = logging.getLogger(__name__)


async def transact(
    device: BLEDevice,
    *,
    write_command: bytes | tuple[bytes, ...] | None = None,
    known_identity: DeviceIdentity | None = None,
    brightness_percent: int | None = None,
) -> tuple[DeviceIdentity | None, LightStatus | None, int | None, bool | None, bool | None]:
    """Send at most one state-changing command, then read controller state."""
    client: BleakClient = await establish_connection(
        BleakClient, device, device.address, max_attempts=2
    )
    queue: asyncio.Queue[bytes] = asyncio.Queue()
    decoder = FrameDecoder()

    def notification(_handle: object, data: bytearray) -> None:
        _LOGGER.debug("BLE RX: %s", data.hex())
        for frame in decoder.feed(bytes(data)):
            queue.put_nowait(frame)

    async def send(raw: bytes) -> None:
        _LOGGER.debug("BLE TX: %s", raw.hex())
        await client.write_gatt_char(WRITE_UUID, raw, response=False)

    async def await_reply(
        parser: Callable[[bytes], DeviceIdentity | LightStatus | int | None],
        timeout: float = 3.0,
    ) -> DeviceIdentity | LightStatus | int | None:
        loop = asyncio.get_running_loop()
        deadline = loop.time() + timeout
        while loop.time() < deadline:
            try:
                frame = await asyncio.wait_for(queue.get(), deadline - loop.time())
            except TimeoutError:
                return None
            decoded = parser(frame)
            if decoded is not None:
                return decoded
        return None

    try:
        await client.start_notify(NOTIFY_UUID, notification)
        if brightness_percent is not None:
            await send(packet(1))
            current = await await_reply(parse_status)
            if not isinstance(current, LightStatus):
                raise ConnectionError("Cannot read current effect; brightness unchanged")
            write_command = brightness_command(current, brightness_percent)
        if write_command is not None:
            # No transparent retries: sending an extra power/scene command might
            # have effects the controller cannot report unambiguously.
            if isinstance(write_command, tuple):
                # Verify the exact controller on this connection before any DIY write.
                await send(packet(0))
                fresh = await await_reply(parse_identity)
                if not isinstance(fresh, DeviceIdentity) or not describe(fresh).supports_curtain_presets or fresh.firmware != "4.7.2":
                    raise ConnectionError("DIY test requires verified 25025 firmware 4.7.2")
                known_identity = fresh
                characteristic = client.services.get_characteristic(WRITE_UUID)
                required = max(map(len, write_command))
                if characteristic is None or characteristic.max_write_without_response_size < required:
                    raise ConnectionError(f"DIY requires GATT write capacity {required} bytes; upload not started")
                for raw in write_command:
                    if raw[1] == 0xD0 and raw[6] == 4:
                        await asyncio.sleep(1.2)
                    await send(raw)
                    if raw[1] in (0xD0, 0xD3):
                        ack = await await_reply(lambda frame: 1 if validate(frame) == (raw[1], b"") else None)
                        if ack is None:
                            raise TimeoutError("No display acknowledgement; transfer stopped")
                    if raw == packet(0xDD):
                        reply = await await_reply(lambda frame: 1 if validate(frame) == (0xDD, b"\x01") else None)
                        if reply is None:
                            raise TimeoutError("Text capability not confirmed")
                    await asyncio.sleep(0.35 if raw[1] != 0xDA else 0.30)
            else:
                if write_command[1] == 0xD8:
                    await send(packet(0))
                    fresh = await await_reply(parse_identity)
                    if not isinstance(fresh, DeviceIdentity) or not describe(fresh).supports_curtain_presets or fresh.firmware != "4.7.2":
                        raise ConnectionError("Catalog requires verified curtain firmware")
                    known_identity = fresh
                await send(write_command)
                if write_command[1] == 0xD8:
                    ack = await await_reply(lambda frame: 1 if validate(frame) == validate(write_command) else None)
                    if ack is None:
                        raise TimeoutError("Image selection not confirmed")
                if write_command[1] in (0xE0, 0x0F):
                    reply = await await_reply(lambda frame: parse_setting(frame, write_command[1]))
                    if reply != write_command[3]:
                        raise ConnectionError("Hardware setting not confirmed")
        identity = known_identity
        if identity is None:
            await send(packet(0x00))
            response = await await_reply(parse_identity)
            if isinstance(response, DeviceIdentity):
                identity = response
        await send(packet(0x01))
        status = await await_reply(parse_status)
        speed = None
        if describe(identity).supports_curtain_presets:
            await send(speed_command())
            reply = await await_reply(parse_speed, timeout=1.5)
            if isinstance(reply, int):
                speed = reply
        settings = [None, None]
        if describe(identity).supports_curtain_presets and identity.firmware == "4.7.2":
            for i, cmd in enumerate((0xE0, 0x0F)):
                await send(setting_command(cmd))
                reply = await await_reply(lambda frame: parse_setting(frame, cmd), timeout=1.5)
                if reply is not None:
                    settings[i] = bool(reply)
        return identity, status if isinstance(status, LightStatus) else None, speed, *settings
    finally:
        await client.disconnect()
