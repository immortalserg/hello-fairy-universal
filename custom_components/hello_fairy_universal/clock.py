"""Native curtain clock commands."""
from datetime import datetime
from zoneinfo import ZoneInfo
from .protocol import packet

def clock_sync(now, timezone):
    local = now.astimezone(ZoneInfo(timezone))
    minutes = int(local.utcoffset().total_seconds() / 60)
    return packet(5, int(now.timestamp()).to_bytes(4, "big") + bytes((int(minutes >= 0),)) + abs(minutes).to_bytes(2, "big"))

def clock_scene(brightness):
    if not 15 <= brightness <= 100:
        raise ValueError("Invalid brightness")
    return packet(0xD8, bytes((13, 4, 50, 0, brightness)))
