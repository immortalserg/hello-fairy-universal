"""Conservative model identification from device-reported BLE metadata."""
from __future__ import annotations

from dataclasses import dataclass

from .protocol import DeviceIdentity


@dataclass(frozen=True)
class Model:
    label: str
    family: str
    supports_curtain_presets: bool = False


UNKNOWN_MODEL = Model("Hello Fairy BLE (unidentified)", "unknown")


def describe(identity: DeviceIdentity | None) -> Model:
    if identity is None:
        return UNKNOWN_MODEL
    # Never identify a device from its advertised name alone.
    if (
        identity.model_id == "25025"
        and identity.led_count == 400
        and identity.columns == 20
        and identity.rows == 20
        and identity.diy_type == 3
    ):
        return Model("Curtain Light 400 LED (20×20)", "curtain", True)
    return Model(f"Hello Fairy controller {identity.model_id}", "generic")


def scene_name(number: int) -> str:
    """Placeholder until the official application's scene mapping is proven."""
    if not 1 <= number <= 58:
        raise ValueError("Scene number must be 1..58")
    return f"Effect {number:02d}"


def scene_number(name: str) -> int | None:
    for number in range(1, 59):
        if name == scene_name(number):
            return number
    return None
