[← Lumi Voice](../README.de.md) · 🇩🇪 Deutsch · [🇬🇧 English](usage.md)

# Bedienung

Bedient wird Lumi über Home Assistant. Auf dem Touchscreen weckt oder
schließt Antippen das Display bzw. bricht einen laufenden Sprachvorgang ab;
bei aktiviertem **Swipe Standby Pages** blättert Wischen nach links oder
rechts durch die Standby-Seiten. Bei aktiviertem **Swipe to Mute** schaltet
Wischen nach oben oder unten im sichtbaren Leerlauf oder Stummzustand das
Mikrofon um; bei ausgeschaltetem Display zuerst tippen.

| Entity (Name in Home Assistant) | Wirkung |
|---|---|
| **Orientation** | Dreht das Bild in 90-Grad-Schritten (0/90/180/270), Touch-Koordinaten drehen mit. |
| **Standby Page** | Clock, Dial, Face, Binary, Segment oder Lumi. Läuft ein Timer, zeigt der Standby unabhängig davon den Countdown. |
| **Display Language** | Sprache der Datumszeile auf der Clock-Standby-Seite (`English`, `German` oder `French`, Standard `English`). |
| **Swipe Standby Pages** | Erlaubt Wischen nach links oder rechts auf einer sichtbaren Standby-Seite, um zwischen den Standby-Seiten zu wechseln (Standard an). |
| **Swipe to Mute** | Wischen nach oben oder unten im sichtbaren Leerlauf oder Stummzustand schaltet **Microphone Muted** um (Standard an). |
| **Standby Timeout** | Wie lange der Bildschirm nach der letzten Berührung anbleibt, bevor er ausgeht (Sekunden, 5–300). |
| **Standby Brightness** | Helligkeit von Clock, Dial, wartendem Face sowie den Statusicons bei Stummschaltung/Verbindungsabbruch (Prozent, 10–100, Standard 80). |
| **Display Brightness** | Helligkeit in aktiven Zuständen: Zuhören, Verarbeitung, Antwort, Ergebnis, Fehler, Hinweis und klingelnder Timer (Prozent, 10–100, Standard 100). |
| **Display Listening Color**, **Display Answering Color** | Farben für Zuhören und Antworten, einschließlich Face und Ergebnisakzenten. Farbname oder `#RRGGBB` eingeben; Standard `#03A9F4` und `#4CAF50`. |
| **Display** | Ein/Aus-Schalter des Bildschirms; Einschalten aus HA weckt den Bildschirm für die Standby-Zeit. |
| **Microphone Muted**, **Wake Word Engine**, **Wake Word Sensitivity** | Sprachbetrieb. |
| **Recognized Text**, **Response** | Frage und Antwort des letzten Vorgangs. |
| **Next Timer**, **Next Timer Name** | Restzeit des nächstfälligen Timers als `H:MM:SS` (z. B. `0:09:58`) und dessen Name; beide leer, solange kein Timer läuft. |
| **Display Touch** (Event) | `single_press` oder `double_press` beim Tippen; `swipe_left`/`swipe_right` auf einer sichtbaren Standby-Seite im Leerlauf ohne laufenden Timer bei aktiviertem **Swipe Standby Pages**; `swipe_up`/`swipe_down` im sichtbaren Leerlauf- oder Stummzustand bei aktiviertem **Swipe to Mute**. Bei Hinweisen und klingelnden Timern ist Wischen deaktiviert; während eines Sprachvorgangs bricht Tippen stattdessen ab. |
| **Battery**, **Charging**, **Mains Power** | Optionale Akku-Diagnose für einen angeschlossenen Li-Ion-Akku (in Home Assistant standardmäßig deaktiviert; bei 100 % am USB-C-Netzteil pausiert das Laden automatisch). |

Alle Einstellungen überstehen einen Neustart.

Farbnamen sind unabhängig von Groß-/Kleinschreibung: black, white, red,
green, blue, yellow, orange, purple, pink, cyan/aqua, magenta/fuchsia, lime,
gray/grey, silver, maroon, olive, navy, teal, brown, gold und violet. Sie
verwenden die üblichen CSS-RGB-Werte (`green` ist also `#008000`); angezeigt
wird der Hexwert.

## Sprachsteuerung

- Wake Word lokal (`micro_wake_word`) oder über Home Assistant — per Entity umschaltbar, ohne Neustart
- Eigenes deutsches Wake Word **„Hey Lumi“** neben Okay Nabu, Hey Jarvis und Hey Mycroft — ab Werk bleibt Okay Nabu aktiv
- **Recognized Text** und **Response** erscheinen als Text-Sensoren in Home Assistant
- Akustische Bestätigung immer: normalerweise die gesprochene Antwort, bei stummer Ausführung ein kurzer Ton
- Rückfragen zeigen ein Fragezeichen statt des Mikrofons
- Fehler sind optisch unterscheidbar: nicht verstanden, Home Assistant nicht erreichbar, echter Fehler
- Antippen bricht einen laufenden Sprachvorgang ab
- Keine Automation nötig — läuft direkt aus der Firmware

## Wake Word „Hey Lumi“

Neben den englischen Modellen von ESPHome bringt Lumi ein eigenes, deutsches
Modell mit. Es läuft wie die anderen komplett auf dem Gerät. Zum Umstellen in
Home Assistant beim Gerät **Wake Word Engine** auf `On Device` lassen und
unter **Aktivierungswort** „Hey Lumi“ wählen. Als **Wake Word Sensitivity**
ist `Low` empfohlen: Im Test war die Erkennung dort genauso gut, die höheren
Stufen bringen nur mehr Fehlauslöser.

Getestet ist es bisher auf einem Gerät und im Wesentlichen mit einer Stimme.
Es reagiert zuverlässig, auch wenn der Befehl ohne Pause folgt („Hey Lumi
mach das Licht an“). In längeren Gesprächen kann es gelegentlich fälschlich
auslösen und schickt dann einige Sekunden Ton an die eingestellte
Assist-Pipeline — in Telefonaten oder Meetings deshalb am besten
**Microphone Muted** einschalten. Das Modell hat eine eigene,
nicht-kommerzielle Lizenz; Herkunft, Messwerte und Lizenz stehen in
[`firmware/wake_words/README.md`](../firmware/wake_words/README.md).

## Home Assistant Voice Support

Mit Home Assistant 2026.12 oder neuer und aktiviertem **Next-generation
voice** unter *Einstellungen → System → Labs* sendet Lumi 1,5 Sekunden
Audio vor der Erkennung von beiden Mikrofonen, damit Voice Support lokal
erkannte Aktivierungswörter prüfen kann. **Wake Word Engine** muss auf
`On Device` stehen; verwende **Okay Nabu**, **Hey Jarvis** oder **Hey
Mycroft**. **Hey Lumi** wird von Voice Support nicht unterstützt. Solange
es aktiviert ist, prüft Home Assistant keines der Aktivierungswörter des
Geräts. Die Funktion ist optional; wenn sie ausgeschaltet ist, funktioniert
Lumi wie bisher. Siehe die
[Dokumentation zur Voice-Support-Integration](https://www.home-assistant.io/integrations/voice_support/).

## Statusanzeige

- Jede Phase ein farbcodiertes Element in der Bildschirmmitte: atmendes Mikrofon (Zuhören), Punktwelle (Verarbeitung), Äqualizer (Antwort), Icon (Fehler/Stumm/nicht bereit)
- Messwerte ("Wie warm ist es im Bad?" — engl. "How warm is it in the bathroom?") erscheinen als große Zahl mit Einheit, kurze Bestätigungen ("Eingeschaltet" — engl. "Turned on") als Haken — erkannt per Heuristik über den Antworttext, setzt die eingebaute Intent-Erkennung voraus (bei einem LLM-Konversationsagenten bleibt es beim Äqualizer)
- Enthält die Antwort das Wort „Nacht" (z. B. das eigene „Gute Nacht"-Skript), erscheint auf der Gesicht-Seite statt des grünen Hakens eine Schlafmütze — sonst wie jede andere Bestätigung. **Diese Erkennung (das Wort „Nacht" ebenso wie die Bestätigungswörter „eingeschaltet"/„gestellt"/… und die Messwert-Einheiten „Grad"/„Prozent"/…) sucht ausschließlich nach deutschen Wörtern im Antworttext** — sie hängt an der Sprache der eigenen Assist-Pipeline, nicht an der Displaysprache der Entities. Läuft die Pipeline auf Englisch, bleibt es bei Messwerten und Bestätigungen beim Äqualizer, weil die englischen Antworttexte diese deutschen Wörter nicht enthalten.

## Standby-Seiten

Sechs Ansichten, umschaltbar über eine Select-Entity oder per Wischen nach
links/rechts auf dem Display (**Swipe Standby Pages**), wirkt sofort:

- **Clock** — Uhrzeit mit Datum
- **Dial** — Strichkranz ohne Zeiger, Stunde und Minute farbig hervorgehoben
- **Face** — wartend umherblickende Augen, dreizehn zufällige Marotten
- **Binary** — 24-Stunden-Zeit als HH MM SS, jede Ziffer als Punkte (von unten: 1, 2, 4, 8) und darunter als Dezimalziffer; weiß auf Schwarz, ungesetzte Punkte gedimmt, ohne Datum
- **Segment** — 24-Stunden-Zeit als HH:MM mit weißen Siebensegmentziffern und festem Doppelpunkt auf Schwarz; ohne Datum und Sekunden
- **Lumi** — Lumi als ganze Figur ohne Uhr: schaut umher, blinzelt, zwinkert, staunt und winkt; von 22 bis 6 Uhr schläft er mit Mütze

Ist **Face** gewählt, übernimmt es auch Zuhören, Verarbeiten und Antworten
(Augen richten sich auf, Mund bewegt sich, Farbwechsel je Phase). **Lumi**
macht das ebenso, die Farbe trägt dort das Licht an seiner Antenne; im
Standby ist es fast aus. Hat er etwas nicht verstanden, leuchtet es rot und auf
seinem Display steht ein Fragezeichen. Bei
allen anderen Seiten bleibt es bei Mikrofon, Punkten und Balken.

## Timer

- Ring am Bildschirmrand, sichtbar auf jeder Seite — im Standby tritt der Countdown an die Stelle der Uhr
- Sticht die gewählte Standby-Seite aus, solange er läuft; während eines Sprachvorgangs bleibt es bei **Face** oder **Lumi**
- Am Ende klingelt es fünf Sekunden lang und eine Glocke erscheint; Antippen beendet beides vorher
- Abbrechen per Sprache ("Timer abbrechen") — kein Bedienelement am Gerät
- Restzeit und Name des nächstfälligen Timers stehen auch als Text-Sensoren in Home Assistant, für Dashboards oder Automationen
- Jede Änderung an einem Timer geht zusätzlich als Ereignis `esphome.assist_timer` an Home Assistant (`aktion`: `started`, `updated`, `cancelled` oder `finished`, dazu `timer_id`, `name`, `total`, `left`, `aktiv`)
- Mit der Aktion `esphome.<gerätename>_hide_timer` blendet Home Assistant einen Timer (`timer_id`) auf dem Gerät aus: Er läuft weiter, wird aber nicht angezeigt und klingelt nicht

## Display-Verhalten

- Standby heißt aus: nach einstellbarer Zeit ohne Berührung schaltet sich der Bildschirm komplett ab (auch bei Stummschaltung oder Verbindungsabbruch — das Statusicon erscheint beim Wechsel, blendet aus und zeigt sich beim Antippen erneut)
- Getrennte Helligkeitsstufen für den Standby (**Standby Brightness**) und aktive Zustände (**Display Brightness** bei Zuhören, Verarbeitung, Antwort, Ergebnis, Fehler, Hinweis und klingelndem Timer) — der Sprung ist selbst das Zeichen
- Tipp und Doppeltipp lösen ein Event in Home Assistant aus
- **Orientation**, **Standby Page**, **Microphone Muted**, Wake Word und Helligkeit als Entities

## Lumi ohne Display

**Der LED-Ring** atmet beim Zuhören blau, läuft beim Verarbeiten orange um und
bei der Antwort grün. In Home Assistant ist er außerdem eine gewöhnliche
RGB-Lampe (**LED Ring**). Was in dieser Anleitung zu Display, Touch und
Standby-Seiten steht, gilt nur für die Variante mit Display.

**Der Präsenzmelder** erscheint in Home Assistant als Belegungssensor.
Reichweite und Empfindlichkeit stellst du ebenfalls dort ein (**Radar Max Move
Distance Gate**, **Radar Max Still Distance Gate** und die Schwellen je Gate).
