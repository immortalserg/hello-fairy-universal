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
