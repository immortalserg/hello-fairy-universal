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
    """Experimental static RGB preview, using zero-based LED addresses."""
    from .protocol import packet
    if len(pattern.rgb) != 1200 or not 1 <= brightness <= 100:
        raise ValueError("Invalid matrix or brightness")
    frames = [packet(0xD0, bytes((0, brightness, 0, 1))),
              packet(0xD0, bytes((0, brightness, 0, 0)))]
    # Three pixels per packet: fits even the default 20-byte ATT payload.
    for start in range(0, 400, 3):
        payload = bytearray((1,))
        for index in range(start, min(start + 3, 400)):
            payload.extend(index.to_bytes(2, "big"))
            payload.extend(pattern.rgb[index * 3:index * 3 + 3])
        frames.append(packet(0xDA, bytes(payload)))
    frames.append(packet(0xD0, bytes((0, brightness, 0, 1))))
    return tuple(frames)
