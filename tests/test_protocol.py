"""Pure-Python regression tests, independent of Home Assistant and vendor sources."""
from __future__ import annotations

import importlib
import sys
import types
import unittest
from pathlib import Path

PACKAGE = "fairy_cleanroom_testpkg"
folder = Path(__file__).resolve().parents[1] / "custom_components" / "hello_fairy_universal"
namespace = types.ModuleType(PACKAGE)
namespace.__path__ = [str(folder)]
sys.modules.setdefault(PACKAGE, namespace)
protocol = importlib.import_module(f"{PACKAGE}.protocol")
models = importlib.import_module(f"{PACKAGE}.models")
discovery = importlib.import_module(f"{PACKAGE}.discovery")


pixels = importlib.import_module(f"{PACKAGE}.pixels")


class ProtocolTest(unittest.TestCase):
    def test_matrix_pattern(self):
        pattern = {"width": 20, "height": 20, "pixels": ["#123456"] * 400}
        self.assertEqual(pixels.Pattern.from_json(pattern).rgb, bytes.fromhex("123456") * 400)
        for invalid in (["#000000"] * 399, ["#invalid"] * 400):
            with self.assertRaises(ValueError):
                pixels.Pattern.from_json({**pattern, "pixels": invalid})

    def test_capture_matrix(self):
        colors = ["#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ffffff"] + ["#000000"] * 395
        frames = pixels.preview_frames(pixels.Pattern.from_json({"width":20,"height":20,"pixels":colors}))
        chunks = [f for f in frames if f[1] == 0xDA]
        self.assertEqual([len(f) for f in chunks], [242]*5+[20])
        entries = b"".join(protocol.validate(f)[1][1:] for f in chunks)
        self.assertEqual(len(entries), 1200)
        for addr, color in ((0,0),(20,60),(40,120),(60,30),(80,255),(1,254)):
            self.assertEqual(entries[addr*3:addr*3+3], addr.to_bytes(2,"big")+bytes((color,)))
        self.assertTrue(all(protocol.validate(f) is not None for f in frames))

    def test_hardware_settings(self):
        for cmd, read, on, off in ((0xe0,"aae0008a","aae001018c","aae001008b"),(0x0f,"aa0f00b9","aa0f0101bb","aa0f0100ba")):
            self.assertEqual(protocol.setting_command(cmd).hex(), read)
            self.assertEqual(protocol.setting_command(cmd, True).hex(), on)
            self.assertEqual(protocol.setting_command(cmd, False).hex(), off)
            self.assertEqual(protocol.parse_setting(bytes.fromhex(on), cmd), 1)
            self.assertEqual(protocol.parse_setting(bytes.fromhex(off), cmd), 0)

    def test_packet_checksum(self):
        self.assertEqual(protocol.packet(0x01), bytes.fromhex("aa0100ab"))
        self.assertEqual(protocol.power_command(True), bytes.fromhex("aa020101ae"))
        self.assertEqual(protocol.packet(0x0c, bytes((50,))), bytes.fromhex("aa0c0132e9"))

    def test_countdown(self):
        self.assertEqual(protocol.countdown_command(30, False), bytes.fromhex("aa04050000001e00d1"))
        self.assertEqual(protocol.countdown_command(30, True), bytes.fromhex("aa04050000001e01d2"))
        self.assertEqual(protocol.parse_countdown(protocol.packet(4, bytes.fromhex("0000001e"))), 30)
        self.assertIsNone(protocol.parse_countdown(protocol.packet(4, b"\xff" * 4)))
        self.assertIsNone(protocol.parse_countdown(protocol.packet(4, b"\x00")))
        for duration in (0, -1, 2**31, 1.5, True):
            with self.assertRaises(ValueError):
                protocol.countdown_command(duration, False)

    def test_music(self):
        payload = bytes.fromhex("03313203e8007803e8")
        self.assertEqual(protocol.validate(protocol.music_command(3, True, 50, 100, 120, 1000)), (3, payload))
        status = protocol.parse_status(protocol.packet(1, bytes((0,0,0,1)) + payload))
        self.assertEqual((status.music_mode, status.music_auto, status.sensitivity), (3, True, 50))
        with self.assertRaises(ValueError):
            protocol.music_command(16, False, 50, 100, 120, 1000)

    def test_preset_brightness_scale(self):
        for percent in (0, 1, 15, 50, 100):
            raw = protocol.preset_command(5, percent)
            decoded = protocol.validate(raw)
            self.assertEqual(int.from_bytes(decoded[1][2:4], "big"), percent * 10)
            status = protocol.parse_status(protocol.packet(1, bytes((0,0,0,1,2,5,0,percent))))
            self.assertEqual(status.brightness, percent)
            self.assertEqual(status.preset, 5)

    def test_hsv_brightness_scale(self):
        for percent in (1, 15, 50, 100):
            payload = protocol.validate(protocol.hsv_command(120, 1000, percent))[1]
            self.assertEqual(int.from_bytes(payload[-2:], "big"), percent * 10)
            status = protocol.parse_status(protocol.packet(1, bytes((0,0,0,1)) + payload))
            self.assertEqual(status.brightness, percent)

    def test_speed(self):
        self.assertEqual(protocol.speed_command(), bytes.fromhex("aa0c00b6"))
        self.assertEqual(protocol.speed_command(50), bytes.fromhex("aa0c0132e9"))
        self.assertEqual(protocol.parse_speed(protocol.packet(12, bytes((50,)))), 50)
        self.assertIsNone(protocol.parse_speed(protocol.packet(12, bytes((101,)))))
        with self.assertRaises(ValueError):
            protocol.speed_command(101)

    def test_scene_packet(self):
        self.assertEqual(
            protocol.preset_command(17, 100),
            bytes.fromhex("aa0304021103e8af"),
        )

    def test_status(self):
        frame = protocol.packet(1, bytes((0, 0, 0, 1, 2, 17, 0, 100)))
        status = protocol.parse_status(frame)
        self.assertTrue(status.on)
        self.assertEqual(status.preset, 17)
        self.assertEqual(status.brightness, 100)

    def test_identity_and_model(self):
        data = (
            b"4.6.0" + b"25025" + bytes(10)
            + (400).to_bytes(2, "big") + bytes((20, 0, 20, 0, 3))
        )
        identity = protocol.parse_identity(protocol.packet(0, data))
        self.assertEqual(identity.model_id, "25025")
        self.assertTrue(models.describe(identity).supports_curtain_presets)
        altered = protocol.DeviceIdentity("25025", "4.6.0", 200, 20, 20, 3)
        self.assertFalse(models.describe(altered).supports_curtain_presets)

    def test_frame_reassembly_and_corruption(self):
        frame = protocol.packet(1, bytes((0, 0, 0, 1, 2, 2, 0, 80)))
        decoder = protocol.FrameDecoder()
        self.assertEqual(decoder.feed(frame[:5]), [])
        self.assertEqual(decoder.feed(frame[5:]), [frame])
        self.assertIsNone(protocol.validate(frame[:-1] + b"\x00"))

    def test_discovery(self):
        address = "BE:29:71:00:13:2A"
        self.assertEqual(
            discovery.derived_uuid(address),
            "49535343-be29-7100-132a-9fafd205e455",
        )
        self.assertTrue(
            discovery.matches("", address, [discovery.derived_uuid(address)])
        )
        self.assertFalse(
            discovery.matches("", address, ["12345678-0000-0000-0000-000000000000"])
        )

    def test_effect_names_are_explicitly_unverified(self):
        self.assertEqual(models.scene_name(1), "Effect 01")
        self.assertEqual(models.scene_number("Effect 58"), 58)
        self.assertIsNone(models.scene_number("Candy Cane"))


if __name__ == "__main__":
    unittest.main()
