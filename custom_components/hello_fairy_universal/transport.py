"""Minimal serialized Bluetooth transaction transport.

One connection per transaction prevents stale device handles and accidental
parallel writes through a Bluetooth proxy. Never retry an uncertain write.
"""
from __future__ import annotations

import asyncio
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
)


async def transact(
    device: BLEDevice,
    *,
    write_command: bytes | None = None,
    known_identity: DeviceIdentity | None = None,
) -> tuple[DeviceIdentity | None, LightStatus | None, int | None]:
    """Send at most one state-changing command, then read controller state."""
    client: BleakClient = await establish_connection(
        BleakClient, device, device.address, max_attempts=2
    )
    queue: asyncio.Queue[bytes] = asyncio.Queue()
    decoder = FrameDecoder()

    def notification(_handle: object, data: bytearray) -> None:
        for frame in decoder.feed(bytes(data)):
            queue.put_nowait(frame)

    async def await_reply(
        parser: Callable[[bytes], DeviceIdentity | LightStatus | int | None],
        timeout: float = 3.0,
    ) -> DeviceIdentity | LightStatus | None:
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
        if write_command is not None:
            # No transparent retries: sending an extra power/scene command might
            # have effects the controller cannot report unambiguously.
            await client.write_gatt_char(WRITE_UUID, write_command, response=False)
        identity = known_identity
        if identity is None:
            await client.write_gatt_char(WRITE_UUID, packet(0x00), response=False)
            response = await await_reply(parse_identity)
            if isinstance(response, DeviceIdentity):
                identity = response
        await client.write_gatt_char(WRITE_UUID, packet(0x01), response=False)
        status = await await_reply(parse_status)
        speed = None
        if describe(identity).supports_curtain_presets:
            await client.write_gatt_char(WRITE_UUID, speed_command(), response=False)
            reply = await await_reply(parse_speed, timeout=1.5)
            if isinstance(reply, int):
                speed = reply
        return identity, status if isinstance(status, LightStatus) else None, speed
    finally:
        await client.disconnect()
