# Hello Fairy Universal

**Developed by Kusheev Sergei.**

Independent Home Assistant Bluetooth Low Energy integration for Hello Fairy-compatible light controllers.

**Clean-room implementation:** all Python source in this repository was written independently. It does not contain code, graphics, GIFs, proprietary scene databases or binaries taken from the manufacturer's APK or from the earlier third-party integration. Protocol byte layouts and response fields are treated as interoperability facts, not software source to copy.

## Current functionality

- Home Assistant Bluetooth and ESPHome Bluetooth Proxy transport (connectable BLE advertisements)
- Manual configuration using BLE MAC address (works even when the advertised name is just an address)
- Discovery of standard and MAC-derived Hello Fairy advertisement UUIDs
- On/off, RGB and brightness; current scene status
- Safe model identification from device-reported model ID, firmware, LED count and matrix dimensions
- Curtain Light 400 LED / 20×20 preset selection (1–58) **only when model and layout both match**
- Diagnostic sensors: model ID, model family, firmware, LEDs, matrix size
- Concurrent use with the original `hello_fairy_ble` integration is refused for the **same device address**, avoiding simultaneous control
- Unverified scene descriptions are deliberately labelled `Effect 01` through `Effect 58`, not incorrectly attributed to the official app

Other product families are recognized as generic controllers until their packet behavior has been verified. DIY matrix uploads, manufacturer catalog names, animations, remote firmware updates and timers are **not** included in this initial clean-room build.

## Installation

1. In HACS, use **Custom repositories** and add `https://github.com/immortalserg/hello-fairy-universal` as **Integration**, or copy the `custom_components/hello_fairy_universal` directory into Home Assistant's `/config/custom_components/`.
2. Restart Home Assistant.
3. Open **Settings → Devices & services → Add integration → Hello Fairy Universal**.
4. Enter the Bluetooth MAC address of your light, e.g. `BE:29:71:00:13:2A`. Switch off the official phone app while pairing, to avoid BLE connection contention.
5. After first successful status read, view the device diagnostics for model information. Preset control is enabled only for a positively identified 400-LED curtain.

**Note:** This is an early implementation; automated pure-Python protocol tests are provided, but physical hardware compatibility with particular firmware versions still requires validation. Do not delete an existing working Home Assistant integration until the replacement has been tested. Replacing a repository does not automatically migrate HACS installations.

## License

Copyright (c) 2026 Kusheev Sergei.

The original source code of this project is licensed under the [MIT License](LICENSE).

This license does not cover third-party software, manufacturer assets or trademarks. Please respect applicable manufacturer terms when using the devices.

## Lovelace card

After integration setup, add a dashboard resource of type JavaScript module:

`/hello_fairy_universal/hello-fairy-card.js`

Add the Hello Fairy Universal card from the card picker or use:

```yaml
type: custom:hello-fairy-card
entity: light.your_curtain
matrix_editor: true
```

The optional pixel editor is local only: it can paint, clear and export a 20×20 JSON pattern, but cannot upload to the controller yet. Effect names are currently numeric placeholders.

## Preview artwork

Preset pixel artwork originates from the Hello Fairy mobile application; rights remain with the respective copyright holders. See [ASSET_CREDITS.md](ASSET_CREDITS.md). The MIT software license does not cover third-party artwork.
