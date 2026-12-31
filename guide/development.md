[← Lumi Voice](../README.md) · 🇬🇧 English · [🇩🇪 Deutsch](development.de.md)

# For Developers

## Repository Layout

| Folder | Contents |
|---|---|
| [`firmware/`](../firmware/) | One device file per variant, plus `packages/`, sounds, and wake word |
| [`firmware/packages/common/`](../firmware/packages/common/) | Voice logic, Wi-Fi, updates, and settings shared by all variants |
| [`firmware/packages/display/`](../firmware/packages/display/) | Screen, touch, and user interface |
| [`firmware/packages/headless/`](../firmware/packages/headless/) | LED ring for the variants without a display |
| [`firmware/packages/waveshare/`](../firmware/packages/waveshare/), [`devkit/`](../firmware/packages/devkit/) | The two boards |
| [`firmware/packages/waveshare-185c/`](../firmware/packages/waveshare-185c/) | Waveshare ESP32-S3-Touch-LCD-1.85C, 360 × 360 |
| [`blueprints/`](../blueprints/) | Blueprints for Home Assistant |
| [`guide/`](.) | These guides and their pictures |
| [`stl/`](../stl/) | Printed parts for the enclosure |
| [`docs/`](../docs/) | Flashing page and released firmware |

## Waveshare ESP32-S3-Touch-LCD-1.85C

`lumi-185c-v1.yaml` and `lumi-185c-v2.yaml` build Lumi with display for this board. The revision is
printed on the board: V2 says "Rev2.0" or higher, V1 has no marking. They only differ in their audio
hardware. The 360 px interface is calculated from the large one. After changing
`packages/display/ui.yaml` or `packages/common/substitutions.yaml`, run this in `firmware/`:

```bash
python3 tools/ui_360.py
```

## Background

Lumi is **not a fork** of Nabu Casa's official firmware, but an
independent build for different hardware (round AMOLED instead of an LED
ring or rectangular display). Only the *pattern* of how wake word, voice
sessions, and timers are modeled as ESPHome scripts is carried over,
following:

- [`esphome/home-assistant-voice-pe`](https://github.com/esphome/home-assistant-voice-pe) — Nabu Casa's Home Assistant Voice Preview Edition
- [`esphome/wake-word-voice-assistants`](https://github.com/esphome/wake-word-voice-assistants) — reference configuration for the ESP32-S3-Box-3

Since the device files don't pull in any external package dependency, only
local files from this repo, changes to the official repos don't
automatically land here.

## License

The code is under the [MIT license](../LICENSE). The embedded sounds in
`firmware/sounds/` have their own license (CC BY 4.0) — see
[`firmware/sounds/README.md`](../firmware/sounds/README.md). The "Hey Lumi" wake word model in
`firmware/wake_words/` is under CC BY-NC 4.0, so it may only be used
non-commercially — see [`firmware/wake_words/README.md`](../firmware/wake_words/README.md).
