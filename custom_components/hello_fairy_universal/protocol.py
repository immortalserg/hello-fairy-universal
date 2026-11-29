"""Independently written interoperable BLE packet encoding and decoding.

Based on wire-format observations; no vendor/third-party implementation copied.
Unrecognized notifications are deliberately ignored rather than interpreted
as valid status.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DeviceIdentity:
    model_id: str
    firmware: str
    led_count: int
    columns: int
    rows: int
    diy_type: int


@dataclass(frozen=True)
class LightStatus:
    on: bool
    mode: int
    brightness: int | None = None
    preset: int | None = None
    hue: int | None = None
    saturation: int | None = None
    music_mode: int | None = None
    music_auto: bool | None = None
    sensitivity: int | None = None


def packet(command: int, data: bytes = b"") -> bytes:
    """Construct a bounded 0xAA command with additive 8-bit checksum."""
    if not 0 <= command <= 255 or len(data) > 255:
        raise ValueError("Invalid BLE command or payload length")
    raw = bytes((0xAA, command, len(data))) + data
    return raw + bytes((sum(raw) & 0xFF,))


def validate(raw: bytes) -> tuple[int, bytes] | None:
    """Accept only a complete and checksum-correct AA frame."""
    if len(raw) < 4 or raw[0] != 0xAA or len(raw) != raw[2] + 4:
        return None
    if (sum(raw[:-1]) & 255) != raw[-1]:
        return None
    return raw[1], raw[3:-1]


def power_command(enabled: bool) -> bytes:
    return packet(0x02, bytes((int(enabled),)))


def preset_command(number: int, brightness_percent: int = 100) -> bytes:
    if not 1 <= number <= 255 or not 0 <= brightness_percent <= 100:
        raise ValueError("Preset must be 1..255 and brightness 0..100")
    # 0x03 / mode 2 / preset / brightness in tenths of a percent.
    return packet(0x03, bytes((2, number)) + (brightness_percent * 10).to_bytes(2, "big"))


def hsv_command(hue: int, saturation: int, brightness_percent: int) -> bytes:
    if not 0 <= hue <= 359 or not 0 <= saturation <= 1000:
        raise ValueError("Invalid hue/saturation")
    if not 0 <= brightness_percent <= 100:
        raise ValueError("Brightness must be 0..100")
    payload = (
        bytes((1,))
        + hue.to_bytes(2, "big")
        + saturation.to_bytes(2, "big")
        + (brightness_percent * 10).to_bytes(2, "big")
    )
    return packet(0x03, payload)


def parse_identity(raw: bytes) -> DeviceIdentity | None:
    response = validate(raw)
    if response is None or response[0] != 0x00:
        return None
    payload = response[1]
    if len(payload) < 27:
        return None
    try:
        firmware = payload[:5].rstrip(b"\0").decode("ascii").strip()
        model = payload[5:20].split(b"\0", 1)[0].decode("ascii").strip()
    except UnicodeDecodeError:
        return None
    if not model or not firmware:
        return None
    return DeviceIdentity(
        model_id=model,
        firmware=firmware,
        led_count=int.from_bytes(payload[20:22], "big"),
        columns=payload[22],
        rows=payload[24],
        diy_type=payload[26],
    )


def parse_status(raw: bytes) -> LightStatus | None:
    response = validate(raw)
    if response is None or response[0] != 0x01:
        return None
    payload = response[1]
    if len(payload) < 5 or payload[3] not in (0, 1):
        return None
    mode = payload[4]
    if mode == 2:
        if len(payload) < 8:
            return None
        value = int.from_bytes(payload[6:8], "big")
        return LightStatus(
            on=bool(payload[3]),
            mode=mode,
            preset=payload[5],
            brightness=value if 0 <= value <= 100 else None,
        )
    if mode == 1:
        if len(payload) < 11:
            return None
        hue = int.from_bytes(payload[5:7], "big")
        saturation = int.from_bytes(payload[7:9], "big")
        value = int.from_bytes(payload[9:11], "big")
        return LightStatus(
            on=bool(payload[3]),
            mode=mode,
            brightness=round(value / 10) if value <= 1000 else None,
            hue=hue if hue <= 359 else None,
            saturation=saturation if saturation <= 1000 else None,
        )
    if mode == 3:
        if len(payload) < 13 or payload[5] & 15 not in (0, 1):
            return None
        return LightStatus(on=bool(payload[3]), mode=3,
            music_mode=payload[5] >> 4, music_auto=bool(payload[5] & 15),
            sensitivity=payload[6], brightness=round(int.from_bytes(payload[7:9], "big") / 10),
            hue=int.from_bytes(payload[9:11], "big"),
            saturation=int.from_bytes(payload[11:13], "big"))
    return LightStatus(on=bool(payload[3]), mode=mode)


class FrameDecoder:
    """Reassemble fragmented frames, reject corrupt data and resynchronize."""

    def __init__(self) -> None:
        self._buffer = bytearray()

    def feed(self, data: bytes) -> list[bytes]:
        self._buffer.extend(data)
        frames: list[bytes] = []
        while self._buffer:
            if self._buffer[0] != 0xAA:
                del self._buffer[0]
                continue
            if len(self._buffer) < 4:
                break
            expected = self._buffer[2] + 4
            if len(self._buffer) < expected:
                break
            candidate = bytes(self._buffer[:expected])
            if validate(candidate) is None:
                del self._buffer[0]
                continue
            frames.append(candidate)
            del self._buffer[:expected]
        return frames


def speed_command(value: int | None = None) -> bytes:
    if value is None:
        return packet(12)
    if not 0 <= value <= 100:
        raise ValueError("Speed must be 0..100")
    return packet(12, bytes((value,)))


def parse_speed(raw: bytes) -> int | None:
    frame = validate(raw)
    if frame is not None and frame[0] == 12 and len(frame[1]) == 1:
        value = frame[1][0]
        if value <= 100:
            return value
    return None


def countdown_command(seconds: int, turn_on: bool) -> bytes:
    """Encode a positive countdown; cancellation is not yet verified."""
    if type(seconds) is not int or not 1 <= seconds <= 0x7fffffff:
        raise ValueError("Countdown must be a positive signed 32-bit duration")
    if type(turn_on) is not bool:
        raise ValueError("Countdown action must be boolean")
    return packet(4, seconds.to_bytes(4, "big") + bytes((int(turn_on),)))


def parse_countdown(raw: bytes) -> int | None:
    frame = validate(raw)
    if frame is None or frame[0] != 4 or len(frame[1]) < 4:
        return None
    value = int.from_bytes(frame[1][:4], "big", signed=True)
    return value if value >= 0 else None


def music_command(mode: int, auto: bool, sensitivity: int, brightness: int, hue: int, saturation: int) -> bytes:
    """Encode music settings; supported mode IDs depend on the controller."""
    for value, maximum in ((mode, 15), (sensitivity, 255), (brightness, 100), (hue, 359), (saturation, 1000)):
        if type(value) is not int or not 0 <= value <= maximum:
            raise ValueError("Music parameter out of range")
    if type(auto) is not bool:
        raise ValueError("Auto must be boolean")
    return packet(3, bytes((3, mode * 16 + int(auto), sensitivity)) +
                  b"".join(v.to_bytes(2, "big") for v in (brightness * 10, hue, saturation)))


def brightness_command(status: LightStatus, percent: int) -> bytes:
    """Preserve the actual controller mode; never guess a white color."""
    if status.mode == 2 and status.preset:
        return preset_command(status.preset, percent)
    if status.mode == 1 and status.hue is not None and status.saturation is not None:
        return hsv_command(status.hue, status.saturation, percent)
    if status.mode == 3 and None not in (status.music_mode, status.music_auto, status.sensitivity, status.hue, status.saturation):
        return music_command(status.music_mode, status.music_auto, status.sensitivity, percent, status.hue, status.saturation)
    raise ValueError("Brightness change unsupported for current controller mode")


def setting_command(command: int, enabled: bool | None = None) -> bytes:
    if command not in (0xE0, 0x0F):
        raise ValueError("Unknown hardware setting")
    return packet(command, b"" if enabled is None else bytes((int(enabled),)))


def parse_setting(raw: bytes, command: int) -> int | None:
    frame = validate(raw)
    if frame and frame[0] == command and frame[1] in (b"\x00", b"\x01"):
        return frame[1][0]
    return None
