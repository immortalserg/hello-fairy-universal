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


def palette_color(rgb: bytes) -> int:
    """Quantize RGB to hue, white or off; no per-pixel brightness."""
    from colorsys import rgb_to_hsv
    h, s, v = rgb_to_hsv(*(c / 255 for c in rgb))
    if v < 0.10:
        return 254
    if s < 0.15:
        return 255
    return round(h * 180) % 180


def preview_frames(pattern: Pattern, brightness: int = 100) -> tuple[bytes, ...]:
    """Full matrix transfer, experimental on firmware 4.7.2."""
    from .protocol import packet
    if (pattern.width, pattern.height) != (20, 20) or len(pattern.rgb) != 1200 or not 15 <= brightness <= 100:
        raise ValueError("Expected 400 pixels and brightness 15..100")
    entries = []
    for address in range(400):
        x, y = divmod(address, 20)
        i = y * 20 + x
        entries.append(address.to_bytes(2, "big") + bytes((palette_color(pattern.rgb[i*3:i*3+3]),)))
    def settings(action):
        return packet(0xD0, bytes((0, brightness, 100, action)))
    return (settings(3), settings(1), packet(0xC4), settings(0),
            *(packet(0xDA, b"\x01" + b"".join(entries[i:i+79]))
              for i in range(0, 400, 79)),
            settings(4), settings(1))
