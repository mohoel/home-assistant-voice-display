[← Lumi Voice](../README.de.md) · 🇩🇪 Deutsch · [🇬🇧 English](blueprints.md)

# Blueprints

Lumi braucht für den normalen Betrieb keine einzige Automation — wer aber
gezielt etwas auf dem Display oder über den Lautsprecher auslösen will oder
Wetter/Timer-Funktionen per Sprache ergänzen möchte, findet hier alle dafür
vorbereiteten Blueprints an einem Ort, im Ordner
[`blueprints/`](../blueprints/): importieren, Eingaben ausfüllen, fertig,
statt eigenes YAML zu schreiben. Servicenamen der Lumi-eigenen Aktionen
hängen vom kompilierten Gerätenamen ab (`esphome.<gerätename>_<aktion>`,
z. B. `esphome.lumi_a0d0a8_show_hint`).

## Hinweis bei Ereignis

Zeigt für eine wählbare Dauer ein Icon mit Text in der Bildschirmmitte,
unabhängig davon, was das Gerät gerade tut — praktisch für alles, wovon die
Firmware selbst nichts wissen kann: eine Türklingel, ein Paket, ein
Leck-Sensor.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fhinweis_bei_ereignis.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fhinweis_bei_ereignis.yaml)

Importieren, daraus eine Automation anlegen und darin auslösende Entity
und Zielzustand wählen (z. B. `binary_sensor.haustuer` → `on`). Als
**Hinweis-Aktion** die eigene `show_hint`-Aktion suchen (Servicename
hängt vom kompilierten Gerätenamen ab, z. B.
`esphome.lumi_a0d0a8_show_hint`) und darin Icon, Text und Anzeigedauer
eintragen, z. B. `icon: mdi:door-open`, `message: Haustür offen`,
`seconds: 15`.

`icon` versteht echte `mdi:`-Namen wie im Home-Assistant-Icon-Picker, aber
nur eine feste, eingebettete Auswahl. Ein nicht gelisteter Name zeigt nur
den Text, kein Icon:

| mdi-Name | Bedeutung |
|---|---|
| `mdi:bell` | Glocke |
| `mdi:door`, `mdi:door-open` | Tür zu, Tür offen |
| `mdi:motion-sensor` | Bewegung erkannt |
| `mdi:water`, `mdi:water-alert` | Wasser, Leck/Wasseralarm |
| `mdi:fire` | Feuer |
| `mdi:thermometer` | Temperatur |
| `mdi:package-variant` | Paket |
| `mdi:lock`, `mdi:lock-open` | Schloss zu, Schloss offen |
| `mdi:battery-alert` | Akku niedrig |
| `mdi:email` | Post |
| `mdi:message-badge`, `mdi:voicemail`, `mdi:phone-missed` | Neue Nachricht, Anrufbeantworter, verpasster Anruf |
| `mdi:alert`, `mdi:alert-circle` | Warnung |
| `mdi:wifi-off` | Verbindung getrennt |
| `mdi:help` | Frage |
| `mdi:check` | Erledigt |
| `mdi:microphone`, `mdi:microphone-off` | Mikrofon an, Mikrofon aus |

Fehlt ein Icon, lässt es sich ergänzen (Details in
[`firmware/packages/display/ui.yaml`](../firmware/packages/display/ui.yaml), Font `font_hint_icon`) — kostet
aber einen Neubau der Firmware.

## Benachrichtigungen und Stimmungen

Für Lumi mit Display. Diese Aktionen brauchen keinen
Blueprint. Gedacht sind sie für Konversationsagenten und andere Projekte, die
Lumis Display nutzen wollen, zum Beispiel
[Mira](https://github.com/miraassist/mira).

| Aktion | Felder | Wirkung |
|---|---|---|
| `esphome.<gerätename>_notify` | `title`, `message`, `icon`, `chime`, `speak`, `tag`, `seconds` | Zeigt Icon und Text. Eine Benachrichtigung mit demselben `tag` ersetzt die vorige, verschiedene stehen nebeneinander an, die jüngste liegt oben. Antippen räumt sie ab. |
| `esphome.<gerätename>_notify_clear` | `tag` | Entfernt die Benachrichtigung mit diesem Kennzeichen. |
| `esphome.<gerätename>_show_mood` | `mood`, `seconds` | Gibt dem Gesicht bis zu 60 Sekunden lang eine Stimmung. |

Home Assistant verlangt immer alle Felder. `title` erscheint nur, wenn
`message` leer ist. Der Text steht groß unter dem Icon und ist deshalb auf
drei Zeilen begrenzt: Bei längeren Nachrichten (ab etwa 40 Zeichen) entfällt
alles nach einem Gedankenstrich (` – `), ein ` · ` beginnt eine neue Zeile, und
was dann noch übersteht, endet mit „...“. `chime` und `speak` bewirken nichts,
für gesprochene Nachrichten ist `assist_satellite.announce` da. Die Icons sind
dieselben wie bei `show_hint`.

Stimmungen sind `happy` (fröhlich), `laughing` (lachend), `surprised`
(überrascht), `skeptical` (skeptisch), `tired` (müde), `winking` (zwinkernd)
und `sad` (traurig); `neutral` beendet eine vorzeitig. Zu sehen sind sie beim
Sprechen und im Leerlauf, und nur mit **Face** oder **Lumi** als Standby-Seite. Beim
Sprechen bewegt sich der Mund weiter, dann tragen vor allem die Augen die
Stimmung. Kommt sie, während Lumi nachdenkt, bleibt sie mindestens bis zum
Ende der Antwort.

## Ansage bei Ereignis

Keine eigene Funktion von Lumi, sondern die eingebaute Home-Assistant-Aktion
`assist_satellite.announce` — funktioniert auf jedem `assist_satellite`-Gerät
(auch Nabu Casas Voice PE) und spielt Text als Ansage ab, ohne Wake Word,
auch während das Gerät gerade lauscht.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fansage_bei_ereignis.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fansage_bei_ereignis.yaml)

Importieren, daraus eine Automation anlegen und darin auslösende Entity,
Zielzustand, das Assist-Satellite-Gerät (z. B. Lumi) und den Text wählen —
etwa `sensor.waschmaschine_status` → `fertig`, „Die Waschmaschine ist
fertig."

Das Blueprint kennt zusätzlich eine Option „Als Rückfrage stellen": nutzt
`ask_question` statt `announce`, erwartet danach eine gesprochene Antwort
und zeigt dabei automatisch das Fragezeichen-Icon. Die optionale
Zusatzaktion lässt sich z. B. mit `show_hint` kombinieren, etwa bei
einer Video-Türklingel.

Umgekehrt melden sich Tipp und Doppeltipp auf den Bildschirm als Event
(`single_press`/`double_press`) bei Home Assistant, auswertbar in einer
eigenen Automation — siehe Entity **Display Touch** unter
[Bedienung](usage.de.md).

## Wetter auf Nachfrage (lokal)

Beantwortet Wetterfragen mit Uhrzeit ("Wie wird das Wetter morgen um 14 Uhr?"
— engl. "What will the weather be like tomorrow at 2 pm?"), für einen Tag ("Wie
wird das Wetter am Dienstag?") oder für jetzt ("Wie ist das Wetter?") mit Icon
und Temperatur auf dem Display. Anders als der Rest der Firmware
braucht das eine einmalige Automation in Home Assistant, weil die Firmware
sonst nie mehr als den gesprochenen Antworttext erfährt.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fwetter_auf_nachfrage.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fwetter_auf_nachfrage.yaml)

Importieren, daraus eine Automation anlegen und darin die eigene
`weather.*`-Entity auswählen (Domain `weather`). Als **Wetter-Aktion**
optional im Aktions-Editor der Automation die eigene `show_weather`-Aktion
des Geräts suchen und darin folgende drei Vorlagen eintragen. Der
Servicename hängt vom kompilierten Gerätenamen ab
(`esphome.<gerätename>_show_weather`, z. B. `esphome.lumi_a0d0a8_show_weather`).

```yaml
condition: "{{ zustand }}"
temperature: "{{ temperatur }}"
unit: "{{ einheit }}"
```

Das Feld `temperature` nimmt im visuellen Editor nur Zahlen an. Deshalb bei
der Aktion über das Drei-Punkte-Menü **In YAML bearbeiten** wählen und die
drei Zeilen dort unter `data:` einsetzen. Im englischen Blueprint heißen die
Vorlagen `{{ condition }}`, `{{ temperature }}` und `{{ unit }}`.

Ergibt z. B. "Morgen um 14 Uhr ist es bewölkt mit 24 Grad." (engl. "Tomorrow
at 2 pm it's cloudy with 24 degrees.") Für einen
ganzen Tag nennt Lumi den Mittelwert aus Höchst- und Tiefstwert. Funktioniert
unabhängig vom gewählten Konversationsagenten, auch bei einem LLM wie Claude.

## Musik abspielen (lokal)

Leitet einen Musikwunsch per Sprache direkt an einen
[Music-Assistant](https://www.music-assistant.io/)-Player weiter — Lumi
selbst spielt dabei nichts, das Zielgerät steckt im Satz. Braucht eine
eingerichtete Music-Assistant-Integration mit mindestens einem Player;
funktioniert mit der eingebauten lokalen Intent-Erkennung genauso wie mit
einem LLM als Konversationsagent, weil der Satzauslöser der Assist-Pipeline
vorgeschaltet ist. Die Automation muss für den Sprachassistenten freigegeben werden.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fmusik_abspielen.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fmusik_abspielen.yaml)

Importieren und daraus eine Automation anlegen — ohne weitere Eingaben nötig.
Nennt der Satz keinen Raum und kein Gerät, spielt automatisch der
Music-Assistant-Player im Bereich des ansprechenden Assist-Geräts, also
derselbe Raum, in dem der Sprachbefehl fiel. Fernseher zählen dabei nicht
mit, sie spielen nur, wenn sie im Satz namentlich genannt werden. Steht im
Raum kein verfügbarer Music-Assistant-Player, bricht der Befehl mit einer
gesprochenen Fehlermeldung ab — ein anderer Raum wird dann nur erreicht, wenn
er im Satz genannt wird. Erkannt werden sechs Medientypen, jeweils eingeleitet mit
"Spiele"/"Höre"/"Spiel":

| Medientyp | Beispielsatz (Deutsch) | Beispielsatz (Englisch, mit der [englischen Blueprint-Fassung](blueprints.de.md)) |
|---|---|---|
| Künstler/Band/Gruppe | "Spiele den Künstler Herbert Grönemeyer im Wohnzimmer" | "Play the artist Herbert Grönemeyer in the living room" |
| Lied/Titel/Song | "Spiele den Titel Bochum im Schlafzimmer" | "Play the song Bochum in the bedroom" |
| Album | "Höre das Album Mensch vom Künstler Herbert Grönemeyer in der Küche" | "Play the album Mensch by the artist Herbert Grönemeyer in the kitchen" |
| Playlist/Wiedergabeliste | "Höre die Playlist Fokus Musik auf dem Sonos" | "Play the playlist Focus Music on the Sonos" |
| Podcast | "Spiele den Podcast Baywatch Berlin" | "Play the podcast Baywatch Berlin" |
| Radiosender/Radio/Sender | "Höre das Radio Deutschlandfunk in der Küche" | "Play the radio station Deutschlandfunk in the kitchen" |

Bei Lied und Album lässt sich zusätzlich ein Künstler nennen — wörtlich mit
dem Wort "Künstler"/"Band"/"Gruppe" ("… vom Künstler …" / "… von der Band
…"), sonst landet der Name als Teil des Titels/Albumnamens, was Music
Assistant meist trotzdem findet, nur weniger präzise. Der optionale Zielraum bzw.
das Zielgerät am Satzende wird zuerst gegen die Namen aller
Music-Assistant-Player geprüft, dann gegen Bereichsnamen; ohne Treffer
zählt der Bereich des ansprechenden Assist-Geräts — findet sich dort kein
Music-Assistant-Player, bricht der Befehl mit einer gesprochenen
Fehlermeldung ab, es gibt keinen weiteren Ausweich-Player.

Bevor etwas abgespielt wird, sucht das Blueprint selbst mit
`music_assistant.search` nach einer eindeutigen Treffer-URI (25 Kandidaten,
bevorzugt ein exakter Namenstreffer), statt sich auf die eingebaute, auf
8 Kandidaten begrenzte Namensauflösung von `play_media` zu verlassen — bei
Radiosendern mit vielen ähnlich benannten Einträgen (z. B. über
Radio-Browser) blieb die sonst öfter erfolglos. Findet auch diese Suche
nichts, greift ersatzweise der rohe gesprochene Name wie zuvor.

Suche und Wiedergabe laufen im Hintergrund, Lumi antwortet sofort mit
"… startet auf …". Das heißt auch: scheitert die Wiedergabe danach, sagt
Lumi nichts mehr dazu, der Fehler steht dann in der Ablaufverfolgung der
Automation. Bleibt die Musik aus und das Log von Music Assistant zeigt
`Spotify Rate Limiter`, hilft eine
[eigene Spotify Client ID](https://www.music-assistant.io/music-providers/spotify/).
Besonders Künstler sind davon betroffen, weil Music Assistant dafür alle
Titel einzeln nachlädt.

Für frei formulierte Musikwünsche ohne festen Satz ("Spiel mal was zum
Entspannen") reicht dieses Blueprint nicht — dafür gibt es
[Musikwunsch](#musikwunsch-nicht-lokal) weiter unten.

**Pause, weiter, nächster Titel und Lautstärke laufen bereits ohne dieses
Blueprint** — das sind eingebaute lokale Intents von Home Assistant
(`HassMediaPause`, `HassMediaUnpause`, `HassMediaNext`, `HassMediaPrevious`,
`HassSetVolume`/`HassSetVolumeRelative`), keine Lumi-eigene Logik. Sätze wie
"Pause", "Weiter", "Nächster Titel" oder "Lauter"/"Leiser um 20 Prozent"
zielen ohne Namen oder Raum automatisch auf den Bereich des ansprechenden
Assist-Geräts — bei Lumi also den Raum, in dem es steht — genau wie bei
Lampen. Stehen dort mehrere `media_player`-Entities (z. B. zusätzlich ein
Fernseher), wird's mehrdeutig; dann hilft ein Name oder Raum im Satz
("Pause auf dem Sonos", "Lauter im Wohnzimmer"). Das gilt unabhängig vom
gewählten Konversationsagenten und ist kein Teil dieses Blueprints — es
läuft schon, ganz ohne Import.

## Standby-Seite per Sprachbefehl (lokal)

Wechselt Lumis Standby-Seite, z. B. mit "Zeige das Zifferblatt" oder "Schalte
auf die Binäruhr" (engl. "Show the dial", "Switch to the binary clock"). Zur
Wahl stehen Clock, Dial, Face, Binary, Segment und Lumi.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fstandby_seite_auf_sprachbefehl.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fen%2Fstandby_seite_auf_sprachbefehl.yaml)

Importieren, daraus eine Automation anlegen und darin Lumis **Standby
Page**-Entity auswählen. Die Sätze für jede Seite lassen sich anpassen. Die
gewählte Seite erscheint, sobald Lumi wieder im Standby ist.

## PixxelVoice: Filament erfragen (lokal)

Sagt dir, welche Filamentrollen du hast, wo sie liegen und ob eine davon
für den nächsten Druck reicht. PixxelVoice ist eine Spracherweiterung für
**[PixxelSpool](https://github.com/pixxelhoff/PixxelSpool)**, die selbst
gehostete Filamentverwaltung für Bambu-Lab-Drucker von
[@pixxelhoff](https://github.com/pixxelhoff), und nach ihr benannt.

| Frage | Antwort (Beispiel) |
|---|---|
| "Wo liegt mein braunes Filament?" | "P L A Matte Latte-Braun in Fach W zwei drei. P L A Basic Braun in Fach W zwei vier." |
| "Habe ich noch schwarzes PETG?" | "Zwei Rollen in der Reserve." |
| "Reicht mein schwarzes PLA für 200 Gramm?" | "Eine Rolle in Fach W eins drei. Das reicht." |
| "Wie viel grünes PLA habe ich noch?" | "Eine Rolle im Drucker. Noch 700 Gramm." |
| "Wie viele Fächer sind noch frei?" | "7 Fächer sind frei." |

**Voraussetzungen:**

- eine laufende **[PixxelSpool](https://github.com/pixxelhoff/PixxelSpool)-Instanz**
  ab 1.4.0-beta.1, in der deine Rollen erfasst sind
- die **[PixxelSpool-Integration](https://github.com/pixxelhoff/pixxelspool-hacs)**
  für Home Assistant ab 0.5.0, mit dieser Instanz gekoppelt
- Home Assistant ab 2024.12

Beide Blueprints verstehen Deutsch und Englisch, es gibt sie deshalb nur in
einer Fassung. In dieser Reihenfolge anlegen:

**1. PixxelVoice Filament**
— das Skript, das die Rollen nachschlägt und den Antwortsatz baut. Die
beiden PixxelSpool-Sensoren und die Sprache der Antworten wählen. Es liest
nur und ändert nichts in PixxelSpool.

[![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fpixxelvoice_filament.yaml)

**2. PixxelVoice Sentences**
— die Automation, die die Fragen erkennt. Das Skript aus Schritt 1 als
Eingabe auswählen. Eigene Sätze lassen sich ergänzen, `{color}` steht
für die Farbe und `{grams}` für die Menge.

[![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flumi%2Fpixxelvoice_sentences.yaml)

Funktioniert mit jedem Assist-Gerät und unabhängig vom gewählten
Konversationsagenten. Wer frei formulieren möchte, gibt zusätzlich das
Skript aus Schritt 1 für Assist frei, das braucht dann eine
KI/LLM-Pipeline. Den Rest kennt PixxelVoice nur bei Rollen, für die
PixxelSpool eine Restmenge führt.

## Freie Wetterfragen (nicht lokal)

Beantwortet offene Fragen ohne festen Satz, z. B. "Wird es morgen regnen?"
(engl. "Will it rain tomorrow?") oder "Wie wird das Wetter übermorgen?"
(engl. "What will the weather be like the day after tomorrow?"). Braucht
eine KI/LLM-Pipeline als Konversationsagent — mit der eingebauten lokalen
Intent-Erkennung funktioniert das nicht.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Ffreie_wetterfragen.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Ffreie_wetterfragen.yaml)

Importieren, daraus ein Skript anlegen und darin die eigene `weather.*`-Entity
auswählen sowie — wie bei „Wetter auf Nachfrage" oben — optional die eigene
`show_weather`-Aktion mit denselben drei Vorlagen. Anschließend das Skript
für Sprachassistenten freigeben.

## Musikwunsch (nicht lokal)

Spielt Musik ohne festen Satz, z. B. "Mach mal Grönemeyer an" (engl. "Put on
some Grönemeyer") oder "Spiel was Entspanntes im Bad" (engl. "Play something
relaxing in the bathroom"). Braucht eine KI/LLM-Pipeline als
Konversationsagent und eine eingerichtete Music-Assistant-Integration — mit
der eingebauten lokalen Intent-Erkennung funktioniert das nicht.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fmusikwunsch.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Fmusikwunsch.yaml)

Importieren, daraus ein Skript anlegen — ohne weitere Eingaben — und das
Skript für Sprachassistenten freigeben. Der Agent wählt Suchbegriff,
Medientyp und Ziel selbst. Nennt der Satz keinen Raum, gibt er den Raum an, in
dem das Gespräch stattfindet; dafür muss das Assist-Gerät einem Bereich
zugeordnet sein. Findet das Skript dort keinen Lautsprecher, meldet es das
dem Agenten samt der verfügbaren Lautsprecher zurück, sodass er nachfragen
kann.

Wie bei „Musik abspielen" oben wird im Hintergrund gesucht und gespielt: die
Antwort kommt sofort, eine danach scheiternde Wiedergabe bleibt ohne Ansage.
Beide Wege lassen sich gleichzeitig nutzen. Passt ein Satz auf die festen
Muster von „Musik abspielen", greift dieser, sonst der Agent.

## Verzögerte Aktionen (nicht lokal)

Führt eine Aktion nach einer Wartezeit aus, z. B. "Schalte das Licht in 5
Minuten aus" (engl. "Turn off the light in 5 minutes"), "Schließe das Rollo
in 10 Minuten" (engl. "Close the blinds in 10 minutes") oder "Fahr das
Rollo in 20 Minuten auf 30 Prozent" (engl. "Set the blinds to 30 percent
in 20 minutes"). Wie bei den freien Wetterfragen ruft der
Konversationsagent das Skript als Werkzeug auf, kein Satzauslöser nötig —
das braucht eine KI/LLM-Pipeline, die eingebaute lokale Intent-Erkennung
kann keine Werkzeuge mit Freitext-Parametern aufrufen. Anders als die
Wetterfunktion ist das kein Lumi-spezifisches Feature: es löst keine
Display-Aktion des Geräts aus und funktioniert mit jedem Assist-fähigen
Eingabeweg (Lumi, App, andere Satellites, …) und mit beliebigen eigenen
Entities — der Name eines Geräts genügt, keine `entity_id` muss von Hand
eingetragen werden.

Für eine Position ist eine ausdrückliche Zahl von 0 bis 100 erforderlich;
fehlende oder ungültige Werte werden abgelehnt, statt das Rollo zu schließen.

Zwei Skript-Blueprints anlegen, in dieser Reihenfolge:

**1. Verzögerte Aktion**
— das Gegenstück, das nach der Wartezeit wirklich etwas tut. Löst
Gerätenamen erst unmittelbar vor dem Warten zu echten `entity_id`s auf und
meldet nicht eindeutig zuordenbare Geräte sofort per
`persistent_notification`, statt erst nach Ablauf der Wartezeit stumm zu
scheitern. Bleibt intern, wird nicht für Assist freigegeben.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fverzoegerte_aktion.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Fverzoegerte_aktion.yaml)

**2. Timer Aktion starten**
— das Werkzeug, das für Assist freigegeben wird. Startet Skript 1 im
Hintergrund und wartet nicht auf dessen Ende, damit Assist sofort antworten
kann. Beim Anlegen die aus Skript 1 erstellte Skript-Instanz als Eingabe
auswählen.

🇩🇪 [![Blueprint importieren](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Ftimer_aktion_starten.yaml)
🇬🇧 [![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flumi-family%2Flumi-voice%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flumi%2Fen%2Ftimer_aktion_starten.yaml)

Danach nur Skript 2 für Assist freigeben; Skript 1 bleibt intern. Der Grund für
die Namensauflösung in Skript 1: Der Konversationsagent bekommt zu einem
Gerät nur Name, Domain und Bereich mitgeteilt, nie die tatsächliche
`entity_id` — eine geratene ID schlägt zuverlässig fehl (Home Assistant
protokolliert das nur als stille `WARNING`, der Aufruf selbst meldet
trotzdem Erfolg).
