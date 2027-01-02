[← Lumi Voice](../README.md) · 🇬🇧 English · [🇩🇪 Deutsch](blueprints.de.md)

# Blueprints

Lumi needs no automation at all for normal operation — but anyone who
wants to trigger something specific on the display or through the
speaker, or add weather/timer functions by voice, finds every ready-made
blueprint for that in one place, in the
[`blueprints/`](../blueprints/) folder: import, fill in the inputs, done,
instead of writing your own YAML. Service names of Lumi's own actions
depend on the compiled device name (`esphome.<device-name>_<action>`, e.g.
`esphome.lumi_a0d0a8_show_hint`).

Each blueprint below comes in **two language versions**: a German one
(with German trigger sentences, for a German-language Assist pipeline) and
an English one (with English trigger sentences, for an English-language
pipeline) — pick the import badge matching your own pipeline's language,
not the language you're reading this in. The exception is PixxelVoice,
which handles both languages in one version.

## Hint on Event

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
| `mdi:message-badge`, `mdi:voicemail`, `mdi:phone-missed` | New message, voicemail, missed call |
| `mdi:alert`, `mdi:alert-circle` | Warning |
| `mdi:wifi-off` | Connection lost |
| `mdi:help` | Question |
| `mdi:check` | Done |
| `mdi:microphone`, `mdi:microphone-off` | Microphone on, microphone off |

If an icon is missing, it can be added (details in
[`firmware/packages/display/ui.yaml`](../firmware/packages/display/ui.yaml), font `font_hint_icon`) — but that
requires rebuilding the firmware.

## Notifications and Moods

For Lumi with display. These actions need no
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

## Announcement on Event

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
[Usage](usage.md).

## Weather on Request (local)

Answers weather questions for a time ("Wie wird das Wetter morgen um 14
Uhr?" — "What will the weather be like tomorrow at 2 pm?"), for a day ("How
will the weather be on Tuesday?") or for right now ("How is the weather?")
with an icon and temperature on the display. Unlike the rest of the firmware, this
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

```yaml
condition: "{{ condition }}"
temperature: "{{ temperature }}"
unit: "{{ unit }}"
```

The visual editor only accepts numbers in the `temperature` field. Open the
action's three-dot menu, choose **Edit in YAML** and put the three lines under
`data:` there. In the German blueprint, the templates are called
`{{ zustand }}`, `{{ temperatur }}` and `{{ einheit }}`.

Produces e.g. "Morgen um 14 Uhr ist es bewölkt mit 24 Grad." ("Tomorrow at
2 pm it's cloudy with 24 degrees.") For a whole day, Lumi
gives the midpoint of the high and low. Works independently of the chosen
conversation agent, including with an LLM like Claude.

## Play Music (local)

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

| Media type | Example sentence (German) | Example sentence (English, with the [English blueprint](blueprints.md)) |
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

## Choose Standby Page by Voice (local)

Switches Lumi's standby page, e.g. with "Show the dial" or "Switch to the
binary clock" (German: "Zeige das Zifferblatt", "Schalte auf die Binäruhr").
You can choose between Clock, Dial, Face, Binary, Segment and Lumi.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fstandby_seite_auf_sprachbefehl.yaml)

🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fstandby_seite_auf_sprachbefehl.yaml)

Import it, create an automation from it, and pick Lumi's **Standby Page**
entity. You can adjust the sentences for each page. The selected page appears
as soon as Lumi returns to standby.

## PixxelVoice: Ask for Filament (local)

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

## Free-Form Weather Questions (not local)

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

## Music Request (not local)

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

## Delayed Actions (not local)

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

Setting a cover position requires an explicit number from 0 to 100; missing
or invalid positions are rejected instead of closing the cover.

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
