🇬🇧 English · [🇩🇪 Deutsch](README.de.md)

# Lumi Voice 🎙️

**A Home Assistant Voice Satellite with a face.**

ESPHome firmware, primarily for the **Waveshare ESP32-S3-Touch-AMOLED-1.75**: a round
466×466 AMOLED with touchscreen and speaker. Instead of a blinking LED ring,
Lumi shows what's happening right on the display — listening, thinking,
replying — optionally with a small animated face. There are also builds
[without a display](#variants), with an LED ring and an optional presence
sensor.

<img width="4032" height="3024" alt="IMG_6913" src="https://github.com/user-attachments/assets/01953505-16d6-4f89-a1f1-64327d13944e" />

## Table of Contents

- [Getting to Know Lumi](#getting-to-know-lumi)
- [Features](#features)
  - [Voice Control](#voice-control)
  - [Status Display](#status-display)
  - [Standby Pages](#standby-pages)
  - [Timer](#timer)
  - [Display Behavior](#display-behavior)
  - [Firmware Updates](#firmware-updates)
- [Variants](#variants)
- [Setup](#setup)
- [Usage](#usage)
- [Blueprints](#blueprints)
  - [Hint on Event](#hint-on-event)
  - [Notifications and Moods](#notifications-and-moods)
  - [Announcement on Event](#announcement-on-event)
  - [Weather on Request (local)](#weather-on-request-local)
  - [Play Music (local)](#play-music-local)
  - [PixxelVoice: Ask for Filament (local)](#pixxelvoice-ask-for-filament-local)
  - [Free-Form Weather Questions (not local)](#free-form-weather-questions-not-local)
  - [Music Request (not local)](#music-request-not-local)
  - [Delayed Actions (not local)](#delayed-actions-not-local)
- [Repository Layout](#repository-layout)
- [Background](#background)
- [License](#license)

## Getting to Know Lumi

Lumi wakes up on the wake word: a blue microphone icon breathes. While
thinking, three dots ripple in a wave, and a green equalizer kicks in for
the reply. When Lumi asks a follow-up question ("Welches Licht meinst du?"
— "Which light do you mean?"), a question mark appears instead of the
microphone — instantly clear whether the device is listening or waiting
for an answer.

Anyone who wants can give Lumi a face: two eyes and a mouth that look
around, blink, and occasionally stick out their tongue while idle — and
carry the same expression while listening, thinking, and replying. Anyone
who prefers it plain gets a large standby clock or a hand-less dial. While
a timer runs, a ring around the screen edge counts down the remaining
time, visible on every page.

Demo: https://youtu.be/bsEPsiw8B5k

Lumi is controlled entirely through Home Assistant — no web UI of its own,
no cloud, no app. On the touchscreen, tapping wakes the display, dismisses a
standby view, or cancels an ongoing voice interaction, swiping left or right
switches between standby pages (configurable), and a single tap and a double
tap can additionally be used as events for your own automations.
**Orientation**, **Standby Page**, **Wake Word Engine**, **Microphone
Muted**, and brightness are all ordinary Home Assistant entities (the
entity names themselves are English, independent of Home Assistant's
language setting — see [Usage](#usage)).

How a request is processed — fully local (Whisper, Piper) or via a
language model like Claude as the conversation agent — is decided entirely
by the [Assist pipeline](https://www.home-assistant.io/voice_control/) in
Home Assistant and needs no adjustment to the firmware.

I built this tool with Claude Code for my own use and my own needs. I'd be
glad if others enjoy it and put it to use. If someone with more coding
experience has notes, criticism, or additions, I'd love to hear them. Have
fun with Lumi!

## Features

### Voice Control
- Wake word locally (`micro_wake_word`) or via Home Assistant — switchable per entity, no restart needed
- Its own German wake word **"Hey Lumi"** alongside Okay Nabu, Hey Jarvis, and Hey Mycroft — Okay Nabu stays the default
- Recognized text and response appear as text sensors in Home Assistant
- Always an acoustic confirmation: normally the spoken reply, a short tone for silently executed commands
- Follow-up questions show a question mark instead of the microphone
- Errors are visually distinguishable: not understood, Home Assistant unreachable, genuine error
- Tapping cancels an ongoing voice interaction
- No automation required — runs straight out of the firmware

### Status Display
- Every phase is one color-coded element in the center of the screen: breathing microphone (listening), wave of dots (processing), equalizer (reply), icon (error/muted/not ready)
- Measured values ("Wie warm ist es im Bad?" — "How warm is it in the bathroom?") appear as a large number with a unit, short confirmations ("Eingeschaltet" — "Turned on") as a checkmark — detected heuristically from the reply text, requires the built-in intent recognition (with an LLM conversation agent it stays at the equalizer)
- If the reply contains the German word „Nacht" ("night", e.g. from your own "Gute Nacht"/"Good Night" script), a sleepy cap appears on the Face page instead of the green checkmark — otherwise treated like any other confirmation. **This detection (the word „Nacht" as well as the German confirmation words „eingeschaltet"/„gestellt"/… and the German measurement units „Grad"/„Prozent"/…) only matches German words in the reply text** — it depends on the language of your own Assist pipeline, not on the display language of the entities. If your pipeline runs in English, measured values and confirmations stay at the equalizer, because the English reply text doesn't contain these German words. Bringing this heuristic up to English replies is a separate, larger piece of work not covered by this release — see [Background](#background) if you want to help.

### Standby Pages
Six views, switchable via a select entity or by swiping left/right on the
display (**Swipe Standby Pages**), takes effect immediately:

- **Clock** — time of day with date
- **Dial** — ring of tick marks without hands, hour and minute highlighted in color
- **Face** — idly wandering eyes, thirteen random quirks
- **Binary** — 24-hour HH MM SS, each digit encoded by dots (bottom to top: 1, 2, 4, 8), with decimal digits below; white on black, unset dots dimmed, no date
- **Segment** — 24-hour HH:MM with white seven-segment digits and a steady colon on black; no date or seconds
- **Lumi** — Lumi as a full figure without a clock: he looks around, blinks, winks, looks surprised, and waves; from 10 pm to 6 am he sleeps in a nightcap

If **Face** is selected, it also takes over listening, processing, and
replying (eyes focus, mouth moves, color changes per phase). **Lumi** does
the same, with the light on his antenna carrying the color; in standby it is
almost off. If he did not understand, it turns red and his display shows a
question mark. With
all other pages it stays with the microphone, dots, and bars.

### Timer
- Ring around the screen edge, visible on every page — in standby, the countdown takes the clock's place
- Overrides the selected standby page while it runs; during a voice interaction it stays with **Face** or **Lumi**
- Rings for five seconds at the end and shows a bell; tapping stops both early
- Cancel by voice ("Timer abbrechen" — "Cancel timer") — no control on the device itself
- Remaining time and name of the next-due timer are also available as text sensors in Home Assistant, for dashboards or automations
- Every change to a timer is also sent to Home Assistant as an `esphome.assist_timer` event (`aktion`: `started`, `updated`, `cancelled`, or `finished`, plus `timer_id`, `name`, `total`, `left`, `aktiv`)
- With the `esphome.<device-name>_hide_timer` action, Home Assistant hides a timer (`timer_id`) on the device: it keeps running but is neither shown nor rings

### Display Behavior
- Standby means off: after a configurable time without a touch, the screen switches off completely (including when muted or disconnected — the status icon appears on change, fades out, and reappears on tap)
- Separate brightness levels for standby (**Standby Brightness**) and active states (**Display Brightness** for listening, processing, reply, results, errors, hints, and a ringing timer) — the jump itself is the signal
- Single and double tap trigger an event in Home Assistant
- Orientation, standby page, mute, wake word, and brightness as entities

### Firmware Updates
Appear under *Settings → Devices → Updates* like with any other Home
Assistant integration — one click installs, no computer needed. Wi-Fi
stays intact, because it was never part of the firmware image.

## Variants

Lumi Voice comes in three variants. Voice control, timers, and updates work
the same in all of them.

| Variant | What you get | What you need |
|---|---|---|
| [**With display**](https://lumi-family.github.io/lumi-voice/#lumi) | Lumi's face, a clock, and timers on a round touchscreen | A ready-made Waveshare board with display, microphone, and speaker |
| [**Without display**](https://lumi-family.github.io/lumi-voice/#lumi-devkit) | An LED ring shows what Lumi is doing and doubles as a lamp | An ESP32-S3 board, a microphone, an amplifier with speaker, and an LED ring |
| [**Without display, with presence sensor**](https://lumi-family.github.io/lumi-voice/#lumi-radar) | The same, and Home Assistant also knows whether someone is in the room | The same parts plus a radar module |

The [flashing page](https://lumi-family.github.io/lumi-voice/) asks a few questions and then shows
the exact parts, the wiring, and the matching firmware.

**The LED ring** breathes blue while listening, circles orange while
processing and green while replying. In Home Assistant, it is also an ordinary
RGB lamp (**LED Ring**). Everything in this README about the display, touch,
and standby pages applies only to the variant with a display.

**The presence sensor** appears in Home Assistant as an occupancy sensor. Its
range and sensitivity are set there as well (**Radar Max Move Distance
Gate**, **Radar Max Still Distance Gate**, and the thresholds per gate).

## Setup

### Hardware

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

#### Enclosure (optional)

<p align="center">
<img src="stl/images/lumi-enclosure.png" alt="Illustration of the enclosure from the front with Lumi's face and from the back with the speaker holes and cable opening" width="420">
</p>

A one-piece, 3D-printed enclosure that takes an ordinary USB-C cable from
below. The plug can be up to about 20 mm wide, 11.5 mm thick and 32 mm long.

There are two versions, depending on whether your board came in a black case.
Their parts can't be mixed.

**Your board has the black case (Ø 51 mm)**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure.stl"><img src="stl/images/part-enclosure.png" alt="Enclosure" width="200"></a>
<br><b>Enclosure</b>
<br>57 × 100 × 38 mm
<br><a href="stl/lumi-enclosure.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-latch.stl"><img src="stl/images/part-latch.png" alt="Speaker latch" width="200"></a>
<br><b>Speaker latch</b>
<br>23 × 10 × 9 mm
<br><a href="stl/lumi-enclosure-latch.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-latch.stl">Download</a>
</td>
</tr>
</table>

**Your board has no case**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case-test-ring.stl"><img src="stl/images/part-no-case-test-ring.png" alt="Test ring" width="200"></a>
<br><b>Test ring</b>
<br><i>Print this first</i><br>53 × 53 × 13 mm
<br><a href="stl/lumi-enclosure-no-case-test-ring.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-test-ring.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case.stl"><img src="stl/images/part-no-case-enclosure.png" alt="Enclosure" width="200"></a>
<br><b>Enclosure</b>
<br>55 × 98 × 38 mm
<br><a href="stl/lumi-enclosure-no-case.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case-latch.stl"><img src="stl/images/part-no-case-latch.png" alt="Speaker latch" width="200"></a>
<br><b>Speaker latch</b>
<br>23 × 10 × 11 mm
<br><a href="stl/lumi-enclosure-no-case-latch.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-latch.stl">Download</a>
</td>
</tr>
</table>

#### Assembling the Enclosure

**You need:** 3 M2 × 12 screws with heads no wider than 3.6 mm, a speaker of
up to 30.3 × 20 × 6.75 mm with an MX1.25 plug (2-pin), and ideally four flat
rubber feet.

**Printing:** The parts already lie the right way, with the back wall of the
enclosure on the bed. PLA, 0.2 mm layers, 4 walls, 40 % infill, no supports.
Enclosure and latch together take about 60 g.

**Check first**

- **Image orientation:** Inside the enclosure, USB-C points down. Before
  installing the board, rotate the image with the **Orientation** entity (90
  or 270) until it is upright that way.
- **Cable:** Plug your USB-C cable into the bare board. Very thick plugs can
  hit the black case or the edge of the glass.
- **With the case:** Unscrew the back cover and pull out the two rubber
  buttons with tweezers. The three brass standoffs should end 10 mm behind
  the front edge of the black ring (not measured from the glass).
- **Without the case:** Place the board in the test ring. The glass has to
  fit without pressure, and the three standoffs have to rest on the tabs, in
  line with the holes.

PWR, BOOT, and the SD slot can't be reached once the board is installed.

**Installing**

1. Put the speaker into its bay from the front, cone facing the sound holes.
   Insert it about 1 mm too high, then slide it down behind the lip.
2. Press the latch in above it. Run the speaker cable through the narrow
   channel in the latch as strain relief. If the cable leaves on the long
   side, run it in an S around the two pins instead.
3. Tuck the spare cable into the open chamber on the right and leave about
   45 mm free up to the plug. It must not lie on the three pillars.
4. Plug the cable into **SPK**, not **BAT**.
5. Insert the board from the front with USB-C pointing down until it rests
   on the three pillars. Without the case, center the glass with three paper
   strips in the gap.
6. Start all three screws from behind, then tighten them in turn by hand.
   They only engage by about 1.4 mm, so don't use force. Pull out the paper
   strips afterwards.
7. Stick on the rubber feet, plug in the USB-C cable from below, and lead it
   out at the back. Lay it down loosely: the enclosure is light, and a firm
   pull on the cable tips it backwards.

**Opening:** Unplug the USB-C cable, remove the screws, and push the board
forward through the screw holes in turn with a blunt 2 mm pin.

### 1. Flash the Firmware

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

### 2. Add to Home Assistant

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

### 3. Updates

From here on, Home Assistant is all you need: new firmware versions appear
under *Settings → Devices → Updates* with an "Install" button, the device
downloads it itself and restarts — no computer needed anymore.

### Beta Program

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

## Usage

Lumi is controlled through Home Assistant. On the touchscreen, tapping wakes
or dismisses the display or cancels an ongoing voice interaction, and swiping
left or right cycles through the standby pages when **Swipe Standby Pages** is
enabled. With **Swipe to Mute** enabled, swiping up or down on the visible idle
or muted screen toggles the microphone; tap first if the screen is off.

| Entity (name in Home Assistant) | Effect |
|---|---|
| **Orientation** | Rotates the image in 90-degree steps (0/90/180/270), touch coordinates rotate along with it. |
| **Standby Page** | Clock, Dial, Face, Binary, Segment, or Lumi. While a timer runs, standby shows the countdown regardless of this setting. |
| **Display Language** | Language of the date line on the Clock standby page (`English` or `German`, default `English`). |
| **Swipe Standby Pages** | Allows swiping left or right on an active standby view to cycle through the standby pages (default on). |
| **Swipe to Mute** | Swiping up or down on the visible idle or muted screen toggles **Microphone Muted** (default on). |
| **Standby Timeout** | How long the screen stays on after the last touch before it turns off (seconds, 5–300). |
| **Standby Brightness** | Brightness of Clock, Dial, idle Face, and the muted/disconnected status icons (percent, 10–100, default 80). |
| **Display Brightness** | Brightness during active states: listening, processing, reply, results, errors, hints, and a ringing timer (percent, 10–100, default 100). |
| **Display Listening Color**, **Display Answering Color** | Colors for listening and answering, including the Face and result accents. Enter a color name or `#RRGGBB`; defaults are `#03A9F4` and `#4CAF50`. |
| **Display** | On/off state of the screen; turning it on from HA wakes the screen for the standby timeout. |
| **Microphone Muted**, **Wake Word Engine**, **Wake Word Sensitivity** | Voice operation. |
| **Recognized Text**, **Response** | Question and answer of the last interaction. |
| **Next Timer**, **Next Timer Name** | Remaining time of the next-due timer as `H:MM:SS` (e.g. `0:09:58`), and its name; both empty while no timer is running. |
| **Display Touch** (event) | `single_press` or `double_press` on a tap; `swipe_left`/`swipe_right` on a visible idle standby page without a running timer when **Swipe Standby Pages** is enabled; `swipe_up`/`swipe_down` on a visible idle or muted screen when **Swipe to Mute** is enabled. Swipes are disabled during hints or ringing timers; during a voice interaction, tapping cancels instead. |
| **Battery**, **Charging**, **Mains Power** | Optional battery diagnostics for a connected Li-Ion cell (disabled by default in Home Assistant; charging automatically pauses at 100% on USB-C power). |

All settings survive a restart.

Color names are case-insensitive: black, white, red, green, blue, yellow,
orange, purple, pink, cyan/aqua, magenta/fuchsia, lime, gray/grey, silver,
maroon, olive, navy, teal, brown, gold, and violet. Names use standard CSS RGB
values (so `green` is `#008000`); the setting displays the resulting hex value.

### Wake Word "Hey Lumi"

Besides ESPHome's English models, Lumi ships its own German model. Like the
others, it runs entirely on the device. To switch, leave **Wake Word Engine**
on `On Device` in Home Assistant and pick "Hey Lumi" under **Wake word**.
`Low` is the recommended **Wake Word Sensitivity**: in testing, detection
was just as good there, and the higher levels only add false triggers.

So far it has been tested on one device and essentially with one voice. It
responds reliably, even when the command follows without a pause ("Hey Lumi
mach das Licht an"). During longer conversations it can occasionally trigger
by mistake and then sends a few seconds of audio to the configured Assist
pipeline — so it's best to turn on **Microphone Muted** during calls or
meetings. The model has its own non-commercial license; origin,
measurements, and license are in
[`firmware/wake_words/README.md`](firmware/wake_words/README.md) (German).

### Home Assistant Voice Support

With Home Assistant 2026.12 or later and **Next-generation voice** enabled
under *Settings → System → Labs*, Lumi sends 1.5 seconds of pre-wake audio
from both microphones so Voice Support can verify on-device detections.
Keep **Wake Word Engine** on `On Device` and use **Okay Nabu**, **Hey
Jarvis**, or **Hey Mycroft**. **Hey Lumi** is not supported by Voice Support;
while it is enabled, Home Assistant does not verify any of the device's wake
words. The feature is optional and Lumi works as before when it is off. See
the [Voice support integration documentation](https://www.home-assistant.io/integrations/voice_support/).

## Blueprints

Lumi needs no automation at all for normal operation — but anyone who
wants to trigger something specific on the display or through the
speaker, or add weather/timer functions by voice, finds every ready-made
blueprint for that in one place, in the
[`blueprints/`](blueprints/) folder: import, fill in the inputs, done,
instead of writing your own YAML. Service names of Lumi's own actions
depend on the compiled device name (`esphome.<device-name>_<action>`, e.g.
`esphome.lumi_a0d0a8_show_hint`).

Each blueprint below comes in **two language versions**: a German one
(with German trigger sentences, for a German-language Assist pipeline) and
an English one (with English trigger sentences, for an English-language
pipeline) — pick the import badge matching your own pipeline's language,
not the language you're reading this in. The exception is PixxelVoice,
which handles both languages in one version.

### Hint on Event

Shows an icon with text in the center of the screen for a chosen duration,
regardless of what the device is currently doing — useful for anything the
firmware itself can't know about: a doorbell, a package, a leak sensor.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fhinweis_bei_ereignis.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fhinweis_bei_ereignis.yaml)

Import it, create an automation from it, and pick the triggering entity
and target state (e.g. `binary_sensor.front_door` → `on`). As the **Hint
Action**, look up your own `show_hint` action (service name depends on
the compiled device name, e.g. `esphome.lumi_a0d0a8_show_hint`) and
fill in icon, text, and duration, e.g. `icon: mdi:door-open`, `message:
Front door open`, `seconds: 15`.

`icon` understands real `mdi:` names just like Home Assistant's icon
picker, but only a fixed, embedded selection. A name that isn't listed
shows only the text, no icon:

| mdi name | Meaning |
|---|---|
| `mdi:bell` | Bell |
| `mdi:door`, `mdi:door-open` | Door closed, door open |
| `mdi:motion-sensor` | Motion detected |
| `mdi:water`, `mdi:water-alert` | Water, leak/water alarm |
| `mdi:fire` | Fire |
| `mdi:thermometer` | Temperature |
| `mdi:package-variant` | Package |
| `mdi:lock`, `mdi:lock-open` | Lock closed, lock open |
| `mdi:battery-alert` | Battery low |
| `mdi:email` | Mail |
| `mdi:message-badge`, `mdi:voicemail`, `mdi:phone-missed` | New message, voicemail, missed call (beta) |
| `mdi:alert`, `mdi:alert-circle` | Warning |
| `mdi:wifi-off` | Connection lost |
| `mdi:help` | Question |
| `mdi:check` | Done |
| `mdi:microphone`, `mdi:microphone-off` | Microphone on, microphone off |

If an icon is missing, it can be added (details in
[`firmware/packages/display/ui.yaml`](firmware/packages/display/ui.yaml), font `font_hint_icon`) — but that
requires rebuilding the firmware.

### Notifications and Moods

*Currently in the beta, for Lumi with display.* These actions need no
blueprint. They are made for conversation agents and other projects that want
to use Lumi's display, for example [Mira](https://github.com/miraassist/mira).

| Action | Fields | Effect |
|---|---|---|
| `esphome.<device-name>_notify` | `title`, `message`, `icon`, `chime`, `speak`, `tag`, `seconds` | Shows an icon and text. A notification with the same `tag` replaces the previous one; different tags wait side by side, the newest is on top. A tap dismisses it. |
| `esphome.<device-name>_notify_clear` | `tag` | Removes the notification with this tag. |
| `esphome.<device-name>_show_mood` | `mood`, `seconds` | Gives the face a mood for up to 60 seconds. |

Home Assistant requires every field. `title` is only shown if `message` is
empty. The text is shown large below the icon and is therefore limited to three
lines: in longer messages (from about 40 characters) everything after a dash
(` – `) is dropped, a ` · ` starts a new line, and whatever still does not fit
ends in "...". `chime` and `speak` have no effect; use `assist_satellite.announce` for
spoken messages. The icons are the same as for `show_hint`.

Moods are `happy`, `laughing`, `surprised`, `skeptical`, `tired`, `winking`,
and `sad`; `neutral` ends one early. They appear while Lumi speaks and when
idle, and only if **Face** or **Lumi** is selected as the standby page. While Lumi speaks,
the mouth keeps moving and mostly the eyes carry the mood. A mood sent while
Lumi is thinking lasts at least until the end of the answer.

### Announcement on Event

Not a feature of Lumi's own, but the built-in Home Assistant action
`assist_satellite.announce` — works on any `assist_satellite` device
(including Nabu Casa's Voice PE) and plays text as an announcement,
without a wake word, even while the device is currently listening.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fansage_bei_ereignis.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fansage_bei_ereignis.yaml)

Import it, create an automation from it, and pick the triggering entity,
target state, the Assist Satellite device (e.g. Lumi), and the text — for
example `sensor.washing_machine_status` → `done`, "The washing machine is
done."

The blueprint also has an "Ask as a follow-up question" option: uses
`ask_question` instead of `announce`, then expects a spoken reply and
automatically shows the question-mark icon while waiting. The optional
extra action can, for example, be combined with `show_hint` — for a
video doorbell.

Conversely, a single tap and a double tap on the screen report themselves
as an event (`single_press`/`double_press`) to Home Assistant, usable in
your own automation — see the **Display Touch** entity under
[Usage](#usage).

### Weather on Request (local)

Answers specific weather questions ("Wie wird das Wetter morgen um 14
Uhr?" — "What will the weather be like tomorrow at 2 pm?") with an icon
and temperature on the display. Unlike the rest of the firmware, this
needs a one-time automation in Home Assistant, because otherwise the
firmware never learns more than the spoken reply text.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fwetter_auf_nachfrage.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fwetter_auf_nachfrage.yaml)

Import it, create an automation from it, and pick your own `weather.*`
entity (domain `weather`). As the optional **Weather Action**, look up
your own `show_weather` action of the device in the automation's action
editor and fill in these three templates. The service name depends on the
compiled device name (`esphome.<device-name>_show_weather`, e.g.
`esphome.lumi_a0d0a8_show_weather`).

```
condition: {{ zustand }}
temperature: {{ temperatur }}
unit: {{ einheit }}
```

Produces e.g. "Morgen um 14 Uhr ist es bewölkt mit 24 Grad." ("Tomorrow at
2 pm it's cloudy with 24 degrees.") Works independently of the chosen
conversation agent, including with an LLM like Claude.

### Play Music (local)

Forwards a spoken music request directly to a
[Music Assistant](https://www.music-assistant.io/) player — Lumi itself
plays nothing, the target device is named in the sentence. Requires a
configured Music Assistant integration with at least one player; works
with the built-in local intent recognition just as well as with an LLM as
the conversation agent, because the Assist pipeline's sentence trigger
runs ahead of it. The automation must be exposed to the voice assistant.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fmusik_abspielen.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fmusik_abspielen.yaml)

Import it, create an automation from it — no further inputs needed. If the
sentence names no room or device, the Music Assistant player in the area
of the addressed Assist device plays automatically, i.e. the same room
the voice command was spoken in. TVs don't count here, they only play
when named in the sentence. If there's no available Music Assistant player
in the room, the command fails with a spoken error message instead — a
different room is only reached if it's named in the sentence. Six media
types are recognized, each introduced with "Play"/"Listen to"/"Put on":

| Media type | Example sentence (German) | Example sentence (English, with the [English blueprint](#blueprints)) |
|---|---|---|
| Artist/band/group | "Spiele den Künstler Herbert Grönemeyer im Wohnzimmer" | "Play the artist Herbert Grönemeyer in the living room" |
| Song/track | "Spiele den Titel Bochum im Schlafzimmer" | "Play the song Bochum in the bedroom" |
| Album | "Höre das Album Mensch vom Künstler Herbert Grönemeyer in der Küche" | "Play the album Mensch by the artist Herbert Grönemeyer in the kitchen" |
| Playlist | "Höre die Playlist Fokus Musik auf dem Sonos" | "Play the playlist Focus Music on the Sonos" |
| Podcast | "Spiele den Podcast Baywatch Berlin" | "Play the podcast Baywatch Berlin" |
| Radio station | "Höre das Radio Deutschlandfunk in der Küche" | "Play the radio station Deutschlandfunk in the kitchen" |

For song and album, an artist can additionally be named — literally with
the word "artist"/"band"/"group", otherwise the name ends up as part of
the title/album name, which Music Assistant usually still finds, just
less precisely. The optional target room or device at the end of the
sentence is first checked against the names of all Music Assistant
players, then against area names; without a match, the area of the
addressed Assist device counts — if there's no Music Assistant player
there, the command fails with a spoken error message, there's no further
fallback player.

Before playing anything, the blueprint itself searches with
`music_assistant.search` for a unique matching URI (25 candidates,
preferring an exact name match), instead of relying on `play_media`'s
built-in name resolution, which is limited to 8 candidates — for radio
stations with many similarly named entries (e.g. via Radio Browser) that
was otherwise often unsuccessful. If this search also finds nothing, the
raw spoken name is used as a fallback, as before.

Search and playback run in the background, and Lumi answers right away with
"Starting … on …". That also means if playback fails afterward, Lumi says
nothing more about it, and the error shows up in the automation trace. If the
music stays off and Music Assistant's log shows `Spotify Rate Limiter`, your
[own Spotify Client ID](https://www.music-assistant.io/music-providers/spotify/)
helps. Artists are affected most, because Music Assistant loads all of their
tracks individually.

For freely phrased music requests without a fixed sentence pattern ("Spiel
mal was zum Entspannen" — "Play something relaxing"), this blueprint isn't
enough — use [Music Request](#music-request-not-local) further down.

**Pause, resume, next track, and volume already work without this
blueprint** — those are built-in local Home Assistant intents
(`HassMediaPause`, `HassMediaUnpause`, `HassMediaNext`, `HassMediaPrevious`,
`HassSetVolume`/`HassSetVolumeRelative`), not Lumi-specific logic.
Sentences like "Pause", "Weiter", "Nächster Titel" or "Lauter"/"Leiser um
20 Prozent" (English: "Pause", "Resume", "Next track", "Louder"/"Lower the
volume by 20 percent") without a name or room automatically target the
area of the addressed Assist device — for Lumi, the room it's standing in
— exactly like with lights. If there are multiple `media_player` entities
in that area (e.g. an additional TV), it becomes ambiguous; a name or room
in the sentence helps then ("Pause auf dem Sonos", "Lauter im
Wohnzimmer"). This works regardless of the chosen conversation agent and
isn't part of this blueprint — it already works, no import required.

### PixxelVoice: Ask for Filament (local)

Tells you which filament spools you have, where they are, and whether one
is enough for the next print. PixxelVoice is a voice add-on for
**[PixxelSpool](https://github.com/pixxelhoff/PixxelSpool)**, the
self-hosted filament manager for Bambu Lab printers by
[@pixxelhoff](https://github.com/pixxelhoff), and is named after it.

| Question | Answer (example) |
|---|---|
| "Where is my brown filament?" | "P L A Matte Latte Brown in slot W two three. P L A Basic Brown in slot W two four." |
| "Do I still have black PETG?" | "Two spools in reserve." |
| "Is my black PLA enough for 200 grams?" | "One spool in slot W one three. That is enough." |
| "How much green PLA do I have left?" | "One spool in the printer. 700 grams left." |
| "How many slots are free?" | "7 slots are free." |

**Requirements:**

- a running **[PixxelSpool](https://github.com/pixxelhoff/PixxelSpool) instance**,
  1.4.0-beta.1 or newer, with your spools in it
- the **[PixxelSpool integration](https://github.com/pixxelhoff/pixxelspool-hacs)**
  for Home Assistant, 0.5.0 or newer, paired with that instance
- Home Assistant 2024.12 or newer

Both blueprints understand German and English, so there is only one version
of each. Set them up in this order:

**1. PixxelVoice Filament**
— the script that looks up the spools and builds the answer. Pick the two
PixxelSpool sensors and the language of the answers (German is the
default). It only reads and changes nothing in PixxelSpool.

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fpixxelvoice_filament.yaml)

**2. PixxelVoice Sentences**
— the automation that recognizes the questions. Pick the script from step 1
as the input. You can add your own sentences: `{color}` stands for the
color, `{grams}` for the amount.

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fpixxelvoice_sentences.yaml)

Works with any Assist device and regardless of the chosen conversation
agent. To ask in your own words, also expose the script from step 1 to
Assist; that requires an AI/LLM pipeline. PixxelVoice only knows what is
left on spools for which PixxelSpool tracks a remaining amount.

### Free-Form Weather Questions (not local)

Answers open-ended questions without a fixed sentence pattern, e.g. "Wird
es morgen regnen?" ("Will it rain tomorrow?") or "Wie wird das Wetter
übermorgen?" ("What will the weather be like the day after tomorrow?").
Needs an AI/LLM pipeline as the conversation agent — this doesn't work
with the built-in local intent recognition.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Ffreie_wetterfragen.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Ffreie_wetterfragen.yaml)

Import it, create a script from it, and pick your own `weather.*` entity
— as with "Weather on Request" above, optionally also your own
`show_weather` action with the same three templates. Afterward, expose the
script to voice assistants.

### Music Request (not local)

Plays music without a fixed sentence pattern, e.g. "Mach mal Grönemeyer an"
("Put on some Grönemeyer") or "Spiel was Entspanntes im Bad" ("Play something
relaxing in the bathroom"). Needs an AI/LLM pipeline as the conversation agent
and a configured Music Assistant integration — this doesn't work with the
built-in local intent recognition.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fmusikwunsch.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Fmusikwunsch.yaml)

Import it, create a script from it — no further inputs needed — and expose
the script to voice assistants. The agent picks the search term, media type
and target itself. If the sentence names no room, it gives the room the
conversation is taking place in, which requires the Assist device to be
assigned to an area. If the script finds no speaker there, it reports that
back to the agent along with the available speakers, so it can ask.

As with "Play Music" above, search and playback run in the background: the
answer comes right away, and playback that fails afterward isn't announced.
Both routes can be used at the same time. If a sentence fits the fixed
patterns of "Play Music", that one takes over, otherwise the agent does.

### Delayed Actions (not local)

Executes an action after a delay, e.g. "Schalte das Licht in 5 Minuten
aus" ("Turn off the light in 5 minutes"), "Schließe das Rollo in 10
Minuten" ("Close the blinds in 10 minutes"), or "Fahr das Rollo in 20
Minuten auf 30 Prozent" ("Set the blinds to 30 percent in 20 minutes"). As
with the free-form weather questions, the conversation agent calls the
script as a tool, no sentence trigger needed — this requires an AI/LLM
pipeline, the built-in local intent recognition can't call tools with
free-text parameters. Unlike the weather feature, this isn't a
Lumi-specific feature: it doesn't trigger any display action on the device
and works with any Assist-capable input path (Lumi, the app, other
satellites, …) and with any of your own entities — the name of a device is
enough, no `entity_id` needs to be entered by hand.

Set up two script blueprints, in this order:

**1. Delayed Action**
— the counterpart that actually does something after the wait. Resolves
device names to real `entity_id`s only right before waiting, and reports
devices that can't be uniquely matched immediately via
`persistent_notification`, instead of silently failing only once the wait
is over. Stays internal, isn't exposed to Assist.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fverzoegerte_aktion.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Fverzoegerte_aktion.yaml)

**2. Start Timed Action**
— the tool that gets exposed to Assist. Starts script 1 in the background
and doesn't wait for it to finish, so Assist can reply immediately. When
setting it up, pick the script instance created from script 1 as the
input.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Ftimer_aktion_starten.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Ftimer_aktion_starten.yaml)

Afterward, expose only script 2 to Assist; script 1 stays internal. The
reason for the name resolution living in script 1: the conversation agent
only receives a device's name, domain, and area, never the actual
`entity_id` — a guessed ID fails reliably (Home Assistant only logs that
as a silent `WARNING`, the call itself still reports success).

## Repository Layout

| Folder | Contents |
|---|---|
| [`firmware/`](firmware/) | One device file per variant, plus `packages/`, sounds, and wake word |
| [`firmware/packages/common/`](firmware/packages/common/) | Voice logic, Wi-Fi, updates, and settings shared by all variants |
| [`firmware/packages/display/`](firmware/packages/display/) | Screen, touch, and user interface |
| [`firmware/packages/headless/`](firmware/packages/headless/) | LED ring for the variants without a display |
| [`firmware/packages/waveshare/`](firmware/packages/waveshare/), [`devkit/`](firmware/packages/devkit/) | The two boards |
| [`blueprints/`](blueprints/) | Blueprints for Home Assistant |
| [`stl/`](stl/) | Printed parts for the enclosure |
| [`docs/`](docs/) | Flashing page and released firmware |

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

The code is under the [MIT license](LICENSE). The embedded sounds in
`firmware/sounds/` have their own license (CC BY 4.0) — see
[`firmware/sounds/README.md`](firmware/sounds/README.md). The "Hey Lumi" wake word model in
`firmware/wake_words/` is under CC BY-NC 4.0, so it may only be used
non-commercially — see [`firmware/wake_words/README.md`](firmware/wake_words/README.md).
