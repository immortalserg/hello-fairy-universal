"""Independent RGB matrix pattern representation, not a BLE upload protocol."""
from dataclasses import dataclass
import re

_COLOR = re.compile(r"#[0-9a-fA-F]{6}")


@dataclass(frozen=True)
class Pattern:
    width: int
    height: int
    rgb: bytes

    @classmethod
    def from_json(cls, data: dict) -> "Pattern":
        if data.get("width") != 20 or data.get("height") != 20:
            raise ValueError("Expected 20×20 matrix")
        pixels = data.get("pixels")
        if not isinstance(pixels, list) or len(pixels) != 400:
            raise ValueError("Expected exactly 400 pixels")
        if any(not isinstance(c, str) or not _COLOR.fullmatch(c) for c in pixels):
            raise ValueError("Invalid RGB color")
        return cls(20, 20, b"".join(bytes.fromhex(c[1:]) for c in pixels))


def preview_frames(pattern: Pattern, brightness: int = 100) -> tuple[bytes, ...]:
    """Limited capture-matched five-pixel test; full uploads remain disabled."""
    from .protocol import packet
    if len(pattern.rgb) != 1200 or not 15 <= brightness <= 100:
        raise ValueError("Expected 400 pixels and brightness 15..100")
    palette = {bytes.fromhex(k): v for k, v in (
        ("ff0000", 0), ("00ff00", 60), ("0000ff", 120),
        ("ffff00", 30), ("ffffff", 255))}
    entries = []
    for i in range(400):
        rgb = pattern.rgb[i*3:i*3+3]
        if rgb == b"\x00\x00\x00":
            continue
        if rgb not in palette:
            raise ValueError("Test supports only red, green, blue, yellow and white")
        entries.append(((i % 20) * 20 + i // 20, palette[rgb]))
    if entries != [(0, 0), (20, 60), (40, 120), (60, 30), (80, 255)]:
        raise ValueError("Only the captured five-pixel test pattern is enabled")
    def settings(action):
        return packet(0xD0, bytes((0, brightness, 100, action)))
    return (settings(3), settings(1), packet(0xC4), settings(0),
            *(packet(0xDA, b"\x01" + addr.to_bytes(2, "big") + bytes((color,)))
              for addr, color in entries),
            settings(4), settings(1))
