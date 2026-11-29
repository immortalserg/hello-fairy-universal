"""Raster text wire format, independently encoded from captured frames."""
from .protocol import packet

def text_frames(glyphs, mode, brightness, speed, foreground, background):
    if not 1 <= len(glyphs) <= 32 or any(len(g) != 32 for g in glyphs):
        raise ValueError("Expected 1..32 glyphs of 32 bytes each")
    if not 0 <= mode <= 5 or not 15 <= brightness <= 100 or not 0 <= speed <= 100:
        raise ValueError("Invalid text parameters")
    if any(c not in (*range(180), 254, 255) for c in (foreground, background)):
        raise ValueError("Invalid palette color")
    data = b"".join(glyphs)
    return (packet(0xDD), packet(0xDD, bytes((0,16,16))),
            packet(0xD3, bytes((mode,brightness,speed,background))),
            *(packet(0xDD, b"\x01"+offset.to_bytes(2,"big")+data[offset:offset+237].ljust(237,b"\x00"))
              for offset in range(0,len(data),237)),
            packet(0xDD, b"\x02"+bytes((foreground,))*len(glyphs)))
