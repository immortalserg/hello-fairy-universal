"""Expose the independently written Lovelace card as a static module."""
from pathlib import Path

from homeassistant.components.http import StaticPathConfig
from homeassistant.components.frontend import add_extra_js_url
from homeassistant.core import HomeAssistant

CARD_URL = "/hello_fairy_universal/hello-fairy-card.js"


async def async_register_card(hass: HomeAssistant) -> None:
    if hass.data.get("hello_fairy_universal_card_registered"):
        return
    await hass.http.async_register_static_paths(
        [StaticPathConfig(CARD_URL, str(Path(__file__).parent / "frontend" / "hello-fairy-card.js"), False), StaticPathConfig("/hello_fairy_universal/hello-fairy-previews.json", str(Path(__file__).parent / "frontend" / "hello-fairy-previews.json"), False)]
    )
    add_extra_js_url(hass, CARD_URL + "?v=0.1.30")
    hass.data["hello_fairy_universal_card_registered"] = True
