[← Lumi Voice](../README.de.md) · 🇩🇪 Deutsch · [🇬🇧 English](development.md)

# Für Entwickler

## Aufbau des Repos

| Ordner | Inhalt |
|---|---|
| [`firmware/`](../firmware/) | Eine Gerätedatei je Variante, dazu `packages/`, Töne und Wake Word |
| [`firmware/packages/common/`](../firmware/packages/common/) | Sprachlogik, WLAN, Updates und Einstellwerte aller Varianten |
| [`firmware/packages/display/`](../firmware/packages/display/) | Bildschirm, Touch und Oberfläche |
| [`firmware/packages/headless/`](../firmware/packages/headless/) | LED-Ring der Varianten ohne Display |
| [`firmware/packages/waveshare/`](../firmware/packages/waveshare/), [`devkit/`](../firmware/packages/devkit/) | Die beiden Boards |
| [`firmware/packages/waveshare-185c/`](../firmware/packages/waveshare-185c/) | Waveshare ESP32-S3-Touch-LCD-1.85C, 360 × 360 |
| [`blueprints/`](../blueprints/) | Blueprints für Home Assistant |
| [`guide/`](.) | Diese Anleitungen und ihre Bilder |
| [`stl/`](../stl/) | Druckteile für das Gehäuse |
| [`docs/`](../docs/) | Flash-Seite und veröffentlichte Firmware |

## Waveshare ESP32-S3-Touch-LCD-1.85C

`lumi-185c-v1.yaml` und `lumi-185c-v2.yaml` bauen Lumi mit Display für dieses Board. Die Revision steht auf
der Platine: V2 trägt „Rev2.0“ oder höher, V1 keinen Aufdruck. Sie unterscheiden sich nur in der
Audio-Hardware. Die 360er-Oberfläche wird aus der großen berechnet. Nach Änderungen an
`packages/display/ui.yaml` oder `packages/common/substitutions.yaml` im Ordner `firmware/` ausführen:

```bash
python3 tools/ui_360.py
```

## Hintergrund

Lumi ist **kein Fork** von Nabu Casas offizieller Firmware, sondern eine
eigenständige Neuentwicklung für andere Hardware (rundes AMOLED statt
LED-Ring bzw. rechteckigem Display). Übernommen ist nur das *Muster*, wie
Wake Word, Sprachsitzungen und Timer als ESPHome-Skripte modelliert werden,
orientiert an:

- [`esphome/home-assistant-voice-pe`](https://github.com/esphome/home-assistant-voice-pe) — Nabu Casas Home Assistant Voice Preview Edition
- [`esphome/wake-word-voice-assistants`](https://github.com/esphome/wake-word-voice-assistants) — Referenzkonfiguration für den ESP32-S3-Box-3

Da die Gerätedateien keine externe Paket-Abhängigkeit einbinden, sondern nur
lokale Dateien aus diesem Repo, kommen Änderungen an den offiziellen Repos
nicht automatisch hier an.

## Lizenz

Der Code steht unter der [MIT-Lizenz](../LICENSE). Die eingebetteten Klänge in
`firmware/sounds/` haben eine eigene Lizenz (CC BY 4.0) — siehe
[`firmware/sounds/README.md`](../firmware/sounds/README.md). Das Wake-Word-Modell „Hey Lumi“ in
`firmware/wake_words/` steht unter CC BY-NC 4.0, ist also nur nicht-kommerziell
nutzbar — siehe [`firmware/wake_words/README.md`](../firmware/wake_words/README.md).
