# Hello Fairy Universal

Independent Home Assistant BLE integration by **Kusheev Sergei**.

## Features

- Local Bluetooth control through Home Assistant or ESPHome Bluetooth Proxy.
- Power, RGB, brightness, preset effects, animation speed, music and countdown controls.
- Visual Lovelace card with list and gallery modes, 15 categories and 106 preset effects for the verified curtain.
- Bundled 20×20 pixel previews (290 frames), optional animated thumbnails.
- Local pixel editor, image import/export and experimental image upload and scrolling text.
- English, Russian, French, German and Luxembourgish card translations.
- Device diagnostics and model detection.

## Compatibility

Curtain Light 400 LED, model 25025, firmware 4.7.2, 20×20: tested on physical hardware with v0.1.28. Other models and firmware are not yet fully verified. Matrix and catalog operations are restricted to compatible devices.

## Installation

1. Add https://github.com/immortalserg/hello-fairy-universal to HACS custom repositories as an Integration.
2. Install Hello Fairy Universal and restart Home Assistant.
3. Go to Settings → Devices & services → Add integration → Hello Fairy Universal.
4. Select the discovered device or enter its Bluetooth MAC address. Close the official mobile app to avoid BLE contention.
5. Add the Hello Fairy Universal card from the dashboard card picker. If the card is not registered, add the JavaScript module resource `/hello_fairy_universal/hello-fairy-card.js`.

## Card configuration

```yaml
type: custom:hello-fairy-card
entity: light.your_curtain
language: auto
effect_view: gallery
gallery_columns: 3
gallery_labels: true
preview_animation: true
matrix_editor: true
```

Language: auto, en, ru, fr, de, lb. Effect view: list or gallery. Gallery columns: 2–4. Optional fields: name, address, speed_entity, model_entity, firmware_entity, matrix_entity. Category icons remain visible; LED previews appear inside categories. No manual preview file installation is required.

## License and artwork

Independently developed software is licensed under [MIT](LICENSE). Preset artwork originates from the Hello Fairy mobile application and is converted into pixel frame data. Rights remain with the respective copyright holders; the MIT license does not cover third-party artwork. See [ASSET_CREDITS.md](ASSET_CREDITS.md).

This project is not affiliated with the manufacturer.

## Automation actions

All actions use the `hello_fairy_universal` domain and require the device Bluetooth address.

| Action | Purpose |
| --- | --- |
| select_image | Catalog group and effect, speed, direction, brightness |
| show_clock | Synchronize clock using HA time zone or explicit IANA zone |
| show_text | Render pre-encoded glyphs; use the card for plain text |
| preview_image | Upload 400 RGB pixels, experimental confirmation required |
| set_countdown | Experimental countdown, confirmation required |
| set_music | Experimental music settings, confirmation required |

Example:

```yaml
action: hello_fairy_universal.select_image
data:
  address: "AA:BB:CC:DD:EE:FF"
  group: 1
  effect: 2
  speed: 50
  brightness: 100
```
