"""Verified group 1 effects, captured on firmware 4.7.2."""
from .protocol import packet, validate

CHRISTMAS = {1: ("Santa on reindeer", True), 2: ("Snowflakes", True),
             3: ("Christmas stocking", False), 4: ("Santa Claus", False),
             5: ("Christmas tree", False), 6: ("Candle", True)}
DIRECTIONS = {"fixed": 0, "up": 1, "down": 2, "left": 3, "right": 4, "flash": 5}

def scene_command(effect, speed, direction, brightness):
    if effect not in CHRISTMAS or direction not in DIRECTIONS:
        raise ValueError("Unknown effect or direction")
    if CHRISTMAS[effect][1] and direction != "fixed":
        raise ValueError("Animated effects have no direction control")
    if not 0 <= speed <= 100 or not 15 <= brightness <= 100:
        raise ValueError("Invalid speed or brightness")
    return packet(0xD8, bytes((1, effect, speed, DIRECTIONS[direction], brightness)))
