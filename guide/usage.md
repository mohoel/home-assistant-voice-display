[← Lumi Voice](../README.md) · 🇬🇧 English · [🇩🇪 Deutsch](usage.de.md)

# Usage

Lumi is controlled through Home Assistant. On the touchscreen, tapping wakes
or dismisses the display or cancels an ongoing voice interaction, and swiping
left or right cycles through the standby pages when **Swipe Standby Pages** is
enabled. With **Swipe to Mute** enabled, swiping up or down on the visible idle
or muted screen toggles the microphone; tap first if the screen is off.

| Entity (name in Home Assistant) | Effect |
|---|---|
| **Orientation** | Rotates the image in 90-degree steps (0/90/180/270), touch coordinates rotate along with it. |
| **Standby Page** | Clock, Dial, Face, Binary, Segment, or Lumi. While a timer runs, standby shows the countdown regardless of this setting. |
| **Display Language** | Language of the date line on the Clock standby page (`English`, `German`, or `French`, default `English`). |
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

## Voice Control

- Wake word locally (`micro_wake_word`) or via Home Assistant — switchable per entity, no restart needed
- Its own German wake word **"Hey Lumi"** alongside Okay Nabu, Hey Jarvis, and Hey Mycroft — Okay Nabu stays the default
- Recognized text and response appear as text sensors in Home Assistant
- Always an acoustic confirmation: normally the spoken reply, a short tone for silently executed commands
- Follow-up questions show a question mark instead of the microphone
- Errors are visually distinguishable: not understood, Home Assistant unreachable, genuine error
- Tapping cancels an ongoing voice interaction
- No automation required — runs straight out of the firmware

## Wake Word "Hey Lumi"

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
[`firmware/wake_words/README.md`](../firmware/wake_words/README.md) (German).

## Home Assistant Voice Support

With Home Assistant 2026.12 or later and **Next-generation voice** enabled
under *Settings → System → Labs*, Lumi sends 1.5 seconds of pre-wake audio
from both microphones so Voice Support can verify on-device detections.
Keep **Wake Word Engine** on `On Device` and use **Okay Nabu**, **Hey
Jarvis**, or **Hey Mycroft**. **Hey Lumi** is not supported by Voice Support;
while it is enabled, Home Assistant does not verify any of the device's wake
words. The feature is optional and Lumi works as before when it is off. See
the [Voice support integration documentation](https://www.home-assistant.io/integrations/voice_support/).

## Status Display

- Every phase is one color-coded element in the center of the screen: breathing microphone (listening), wave of dots (processing), equalizer (reply), icon (error/muted/not ready)
- Measured values ("Wie warm ist es im Bad?" — "How warm is it in the bathroom?") appear as a large number with a unit, short confirmations ("Eingeschaltet" — "Turned on") as a checkmark — detected heuristically from the reply text, requires the built-in intent recognition (with an LLM conversation agent it stays at the equalizer)
- If the reply contains the German word „Nacht" ("night", e.g. from your own "Gute Nacht"/"Good Night" script), a sleepy cap appears on the Face page instead of the green checkmark — otherwise treated like any other confirmation. **This detection (the word „Nacht" as well as the German confirmation words „eingeschaltet"/„gestellt"/… and the German measurement units „Grad"/„Prozent"/…) only matches German words in the reply text** — it depends on the language of your own Assist pipeline, not on the display language of the entities. If your pipeline runs in English, measured values and confirmations stay at the equalizer, because the English reply text doesn't contain these German words. Bringing this heuristic up to English replies is a separate, larger piece of work not covered by this release — see [Background](development.md#background) if you want to help.

## Standby Pages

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

## Timer

- Ring around the screen edge, visible on every page — in standby, the countdown takes the clock's place
- Overrides the selected standby page while it runs; during a voice interaction it stays with **Face** or **Lumi**
- Rings for five seconds at the end and shows a bell; tapping stops both early
- Cancel by voice ("Timer abbrechen" — "Cancel timer") — no control on the device itself
- Remaining time and name of the next-due timer are also available as text sensors in Home Assistant, for dashboards or automations
- Every change to a timer is also sent to Home Assistant as an `esphome.assist_timer` event (`aktion`: `started`, `updated`, `cancelled`, or `finished`, plus `timer_id`, `name`, `total`, `left`, `aktiv`)
- With the `esphome.<device-name>_hide_timer` action, Home Assistant hides a timer (`timer_id`) on the device: it keeps running but is neither shown nor rings

## Display Behavior

- Standby means off: after a configurable time without a touch, the screen switches off completely (including when muted or disconnected — the status icon appears on change, fades out, and reappears on tap)
- Separate brightness levels for standby (**Standby Brightness**) and active states (**Display Brightness** for listening, processing, reply, results, errors, hints, and a ringing timer) — the jump itself is the signal
- Single and double tap trigger an event in Home Assistant
- Orientation, standby page, mute, wake word, and brightness as entities

## Lumi Without a Display

**The LED ring** breathes blue while listening, circles orange while
processing and green while replying. In Home Assistant, it is also an ordinary
RGB lamp (**LED Ring**). Everything in this guide about the display, touch,
and standby pages applies only to the variant with a display.

**The presence sensor** appears in Home Assistant as an occupancy sensor. Its
range and sensitivity are set there as well (**Radar Max Move Distance
Gate**, **Radar Max Still Distance Gate**, and the thresholds per gate).
