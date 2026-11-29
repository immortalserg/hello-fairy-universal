"""Filter Bluetooth advertisements without relying on a friendly device name."""
from __future__ import annotations

import re

from .const import SERVICE_UUID

_MAC = re.compile(r"^(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")


def derived_uuid(address: str) -> str | None:
    if not _MAC.fullmatch(address):
        return None
    chars = address.replace(":", "").lower()
    return f"49535343-{chars[:4]}-{chars[4:8]}-{chars[8:]}-9fafd205e455"


def matches(name: str | None, address: str, uuids: list[str] | tuple[str, ...]) -> bool:
    if name and name.casefold().startswith("hello fairy"):
        return True
    observed = {uuid.lower() for uuid in uuids}
    signature = derived_uuid(address)
    return SERVICE_UUID in observed or (signature is not None and signature in observed)
