[← Lumi Voice](../README.md) · 🇬🇧 English · [🇩🇪 Deutsch](setup.de.md)

# Setup

## Hardware

This section covers the variant with a display. For the others, the
[flashing page](https://lumi-family.github.io/lumi-voice/) lists parts and wiring.

You only need the **Waveshare ESP32-S3-Touch-AMOLED-1.75**. Display and
microphones are on the board, and the speaker plugs into it, so there's
nothing to solder.

> **Known issue: board revision Rev1.1.** On the Rev1.1 revision of the
> standard board (SKU 31261), the image currently appears shifted to the
> left, with a bright band along the right edge. The cause is still being
> investigated in
> [issue #39](https://github.com/lumi-family/lumi-voice/issues/39).
> Other boards run the same firmware without this problem.

## 1. Flash the Firmware

Flashing happens right in the browser, no terminal required:
[lumi-family.github.io/lumi-voice](https://lumi-family.github.io/lumi-voice/)
via [ESP Web Tools](https://esphome.github.io/esp-web-tools/) over Web
Serial in Chrome/Edge — choose your variant, connect the board via USB,
click the button, done.

Right afterward, [Improv Wi-Fi](https://www.improv-wifi.com/) asks for your
Wi-Fi over the same USB connection. If that's skipped, the device instead
opens a hotspot with a captive portal for entering the credentials. These
end up in the device's own flash storage, not in the firmware image, and
therefore survive every later update.

If the board doesn't show up: hold **BOOT**, briefly press **RESET**,
release **BOOT** (download mode).

## 2. Add to Home Assistant

The device announces itself via mDNS under the name of its firmware (such as
`lumi`) and shows up under
*Settings → Devices & Services* as an ESPHome device. When adding it, Home
Assistant asks for an encryption key — a fixed, non-secret placeholder
(also shown on the flashing page in the "After Flashing" accordion), enter
it by hand:

```
Bw1nT2P6zfBP++xn1gTvfloJweHwPrXXRj0I01RdKZk=
```

> **Note on security:** every Lumi uses this same published key and the
> same published OTA password. So anyone **on your local network** can
> connect to the device or flash different firmware onto it. Nothing is
> reachable from the internet. If that matters for your network, build
> the firmware yourself with your own `firmware/secrets.yaml` (your own key
> and OTA password). In that case, don't install updates through Home Assistant:
> they would bring the published placeholders back. Rebuild each new
> version yourself instead.

Afterward, assign an Assist pipeline with STT/TTS in your language under
*Settings → Voice assistants*.

How a request is processed — fully local (Whisper, Piper) or via a
language model like Claude as the conversation agent — is decided entirely
by the [Assist pipeline](https://www.home-assistant.io/voice_control/) in
Home Assistant and needs no adjustment to the firmware.

## 3. Updates

From here on, Home Assistant is all you need: new firmware versions appear
under *Settings → Devices → Updates* with an "Install" button, the device
downloads it itself and restarts — no computer needed anymore.

## Beta Program

New features for Lumi with display arrive as a beta first. Betas can contain
bugs. If you don't join, you are never offered one.

- **Join over Wi-Fi:** on the device page in Home Assistant, enable **Install
  Beta Version** among the disabled entities and press it after about a
  minute. The button is available from version 0.7.0.
- **Join via USB:** whenever a beta is running, the
  [flashing page](https://lumi-family.github.io/lumi-voice/) shows
  a separate button for it. This erases the device, so you enter your Wi-Fi
  again afterward.
- **Updates:** further betas arrive through Home Assistant as usual.
- **Go back:** press **Install Stable Version** on the device page. If the
  device no longer responds, a regular flash helps.

Both buttons start immediately, without asking. Your Wi-Fi stays intact.
