import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "custom_components" / "hello_fairy_universal"

class FrontendAssetsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.js = (ROOT / "frontend/hello-fairy-card.js").read_text()
        cls.catalog = json.loads(re.search(r"const HF_IMAGE_CATALOG = (.*);", cls.js)[1])
        cls.translations = json.loads(re.search(r"const HF_TRANSLATIONS=(.*);", cls.js)[1])
        cls.previews = json.loads((ROOT / "frontend/hello-fairy-previews.json").read_text())

    def test_catalog_and_previews(self):
        keys = [v["key"] for v in self.catalog]
        self.assertEqual(len(keys), 106)
        self.assertEqual(len(set(keys)), len(keys))
        self.assertEqual(set(keys), set(self.previews))
        self.assertEqual(len({v["group"] for v in self.catalog}), 15)
        self.assertEqual(sum(map(len, self.previews.values())), 290)
        for v in self.catalog:
            self.assertEqual(v["key"], f'{v["group"]}:{v["effect"]}')
            frames = self.previews[v["key"]]
            self.assertTrue(1 <= len(frames) <= 32)
            for frame in frames:
                self.assertRegex(frame, r"^[0-9a-fA-F]{2400}$")

    def test_catalog_translations(self):
        for v in self.catalog:
            for key in (v["name"], v["category"]):
                with self.subTest(key=key):
                    values = self.translations.get(key) or self.translations.get(re.sub(r" \d+$", "", key))
                    self.assertIsNotNone(values)
                    self.assertEqual(len(values), 4)
                    self.assertTrue(all(isinstance(x, str) and x.strip() for x in values))

    def test_static_registration(self):
        self.assertIn("/hello_fairy_universal/hello-fairy-previews.json", (ROOT / "frontend.py").read_text())
        self.assertIn("/hello_fairy_universal/hello-fairy-previews.json", self.js)
