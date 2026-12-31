🇬🇧 English · [🇩🇪 Deutsch](README.de.md)

<h1 align="center">Lumi Voice</h1>

<p align="center"><b>Give your Home Assistant a face.</b></p>

<p align="center">
<picture>
<source media="(prefers-reduced-motion: reduce)" srcset="guide/images/lumi-voice-still.webp">
<img src="guide/images/lumi-voice.webp" alt="Rendering: Lumi stands on a wooden sideboard in his light-colored enclosure. On the round display he waves as a little robot, listens, thinks, and answers." width="850">
</picture>
<br><sub>3D rendering with the enclosure you can print yourself</sub>
</p>

<p align="center">
<a href="https://lumi-family.github.io/lumi-voice/"><b>Flash in your browser</b></a> ·
<a href="https://youtu.be/bsEPsiw8B5k">Watch the video</a> ·
<a href="#which-lumi-is-right-for-you">Variants</a> ·
<a href="#up-and-running-in-three-steps">Setup</a> ·
<a href="#guides">Guides</a>
</p>

Lumi is a voice assistant you build yourself. You talk to him, and his face shows
you what is going on. He belongs entirely to your Home Assistant: no app of his
own, no account, no Lumi cloud.

## How You Talk to Each Other

Watch the light on his antenna:

<table>
<tr>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-listening.svg" alt="Lumi with a blue light on his antenna" width="170">
<br><b>🔵 Blue</b>
<br>I'm listening.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-thinking.svg" alt="Lumi looking up, his light is yellow" width="170">
<br><b>🟡 Yellow</b>
<br>I'm thinking.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-answering.svg" alt="Lumi speaking, his light is green" width="170">
<br><b>🟢 Green</b>
<br>I'm answering.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-not-understood.svg" alt="A question mark on Lumi's display, his light is red" width="170">
<br><b>🔴 Red</b>
<br>I didn't get that.
</td>
</tr>
</table>

> **Blue, yellow, and green mean the same everywhere:** on the antenna, when you show
> only Lumi's face, and on the LED ring of the Lumi without a display. A running timer
> is always orange.

When Lumi asks you something, he listens again by himself. A tap on the display
cancels.

## And When Nobody Is Talking?

Then he shows what you like. Swipe to switch.

<table>
<tr>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-clock-en.svg" alt="Clock with date" width="180">
<br><b>Clock</b>
<br>time and date
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-dial.svg" alt="Dial without hands" width="180">
<br><b>Dial</b>
<br>no hands at all
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-face.svg" alt="Lumi's face" width="180">
<br><b>Face</b>
<br>looks around and blinks
</td>
</tr>
</table>

<table>
<tr>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-binary.svg" alt="Binary clock made of dots" width="180">
<br><b>Binary</b>
<br>for tinkerers
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-segment.svg" alt="Digital clock made of segments" width="180">
<br><b>Segment</b>
<br>like your old alarm clock
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-lumi.svg" alt="Lumi as a full figure" width="180">
<br><b>Lumi</b>
<br>as a full figure
</td>
</tr>
</table>

<table>
<tr>
<td align="center" valign="top" width="425">
<img src="guide/images/screen-timer.svg" alt="Timer with an orange ring, seven minutes left" width="180">
<br><b>A timer is running</b>
<br>The ring gets shorter, the time left is in the middle.
</td>
<td align="center" valign="top" width="425">
<img src="guide/images/screen-value-en.svg" alt="21.5 degrees as a large number on the display" width="180">
<br><b>You ask for a reading</b>
<br>The number fills the display. Works with German replies so far.
</td>
</tr>
</table>

After a short time without a touch, the display turns off completely. Nothing glows at
night.

<a name="hint-on-event"></a>

## Just Ask Him

| You say | What you need |
|---|---|
| "Turn off the bathroom light" | nothing else, Home Assistant already does that |
| "Set a ten minute pizza timer" | nothing else |
| "What will the weather be like tomorrow at 2 pm?" | [Weather on Request](guide/blueprints.md#weather-on-request-local) |
| "Play the album Mensch in the kitchen" | [Play Music](guide/blueprints.md#play-music-local) |
| "Where is my brown filament?" | [PixxelSpool](https://github.com/pixxelhoff/PixxelSpool), [here is how to set it up](guide/blueprints.md#pixxelvoice-ask-for-filament-local) |
| "Turn off the light in five minutes" | [Delayed Actions](guide/blueprints.md#delayed-actions-not-local) and an AI model |

Lumi also speaks up by himself if you like: the doorbell rings, the washing machine is
done, a window is open. There are [ready-made blueprints](guide/blueprints.md) for that.

## Which Lumi Is Right for You?

<table>
<tr>
<td align="center" valign="top" width="425">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="guide/images/voice-dark.svg">
<img src="guide/images/voice-light.svg" alt="Lumi with a round display" width="150">
</picture>
<br><b>With display</b>
<br>Face, clock, and timers on a round touchscreen. A ready-made board, no soldering.
<br><br><a href="https://lumi-family.github.io/lumi-voice/#lumi">See the parts and flash</a>
</td>
<td align="center" valign="top" width="425">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="guide/images/no-display-dark.svg">
<img src="guide/images/no-display-light.svg" alt="Lumi without a display, with an LED ring" width="150">
</picture>
<br><b>Without display</b>
<br>An LED ring shows what he is doing and doubles as a lamp. You wire it up yourself.
<br><br><a href="https://lumi-family.github.io/lumi-voice/#lumi-devkit">See the parts and flash</a>
<br><a href="https://lumi-family.github.io/lumi-voice/#lumi-radar">With presence sensor</a>
</td>
</tr>
</table>

## Up and Running in Three Steps

1. **Flash.** Connect the board via USB, open the
   [flashing page](https://lumi-family.github.io/lumi-voice/) in Chrome or Edge, and follow the questions.
2. **Connect to Wi-Fi.** The same page then asks for your Wi-Fi.
3. **Add to Home Assistant.** Lumi appears under *Settings → Devices & Services*. The
   flashing page shows the key you are asked for.

From then on, Home Assistant offers you the updates. Everything else, including
security on your home network and the beta, is in the [setup guide](guide/setup.md).

<a name="assembling-the-enclosure"></a>

## A Home for Lumi

<p align="center">
<a href="guide/enclosure.de.md"><img src="stl/images/lumi-enclosure.png" alt="Enclosure from the front with Lumi's face and from the back" width="400"></a>
</p>

There is an enclosure to print for the Lumi with display:
[print files and assembly guide](guide/enclosure.md).

## Guides

| | |
|---|---|
| **[Setup](guide/setup.md)** | Hardware, Wi-Fi, Home Assistant, security, updates, and beta |
| **[Usage](guide/usage.md)** | All settings, gestures, timers, and the wake word "Hey Lumi" |
| **[Blueprints](guide/blueprints.md)** | Weather, music, hints, announcements, and your own actions |
| **[Enclosure](guide/enclosure.md)** | Print files and assembly |
| **[For developers](guide/development.md)** | Repository layout and background |

## Join In

I built Lumi with Claude Code for my own home, and I'm happy if he moves in with you,
too. Bugs, ideas, and criticism are [welcome](https://github.com/lumi-family/lumi-voice/issues).

**Your display or language is missing?** Open an
[issue](https://github.com/lumi-family/lumi-voice/issues/new) and tell me:

- **Another display:** ready-made ESP32 boards or kits with a built-in display. A link to
  the product and a photo of the board help.
- **Another display language:** so far, the date comes in English, German, and French. An example
  of how you write a date is enough. This only changes the display: our
  [blueprints](guide/blueprints.md) work in German and English only.

Meet the rest of the [Lumi family](https://github.com/lumi-family).

<sub>Code: [MIT](LICENSE) · Sounds: [CC BY 4.0](firmware/sounds/README.md) · Wake word "Hey Lumi": [CC BY-NC 4.0](firmware/wake_words/README.md), non-commercial</sub>
