🇩🇪 Deutsch · [🇬🇧 English](README.md)

<h1 align="center">Lumi Voice</h1>

<p align="center"><b>Dein Home Assistant bekommt ein Gesicht.</b></p>

<p align="center">
<picture>
<source media="(prefers-reduced-motion: reduce)" srcset="guide/images/lumi-voice-still.webp">
<img src="guide/images/lumi-voice.webp" alt="Rendering: Lumi steht in seinem hellen Gehäuse auf einem Holzboard. Auf dem runden Display winkt er als kleiner Roboter, hört zu, denkt nach und antwortet." width="850">
</picture>
<br><sub>3D-Rendering mit dem Gehäuse zum Selberdrucken</sub>
</p>

<p align="center">
<a href="https://lumi-family.github.io/lumi-voice/"><b>Im Browser flashen</b></a> ·
<a href="https://youtu.be/bsEPsiw8B5k">Video ansehen</a> ·
<a href="#welcher-lumi-passt-zu-dir">Varianten</a> ·
<a href="#in-drei-schritten-startklar">Einrichten</a> ·
<a href="#anleitungen">Anleitungen</a>
</p>

Lumi ist ein Sprachassistent zum Selberbauen. Du sprichst mit ihm, und an seinem
Gesicht siehst du, was gerade passiert. Er gehört ganz zu deinem Home Assistant:
keine eigene App, kein Konto, keine Cloud von Lumi.

## So redet ihr miteinander

Achte auf das Licht an seiner Antenne:

<table>
<tr>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-listening.svg" alt="Lumi mit blauem Licht an der Antenne" width="170">
<br><b>🔵 Blau</b>
<br>Ich höre dir zu.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-thinking.svg" alt="Lumi schaut nach oben, sein Licht ist gelb" width="170">
<br><b>🟡 Gelb</b>
<br>Ich denke nach.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-answering.svg" alt="Lumi spricht, sein Licht ist grün" width="170">
<br><b>🟢 Grün</b>
<br>Ich antworte dir.
</td>
<td align="center" valign="top" width="212">
<img src="guide/images/screen-not-understood.svg" alt="Fragezeichen auf Lumis Display, sein Licht ist rot" width="170">
<br><b>🔴 Rot</b>
<br>Das habe ich nicht verstanden.
</td>
</tr>
</table>

> **Blau, Gelb und Grün bedeuten überall dasselbe:** an der Antenne, wenn du nur
> Lumis Gesicht anzeigst, und am LED-Ring des Lumi ohne Display. Ein laufender Timer
> ist immer orange.

Fragt Lumi zurück, hört er danach von selbst wieder zu. Mit einem Tipp aufs
Display brichst du ab.

## Und wenn niemand spricht?

Dann zeigt er, was dir gefällt. Du wechselst mit einem Wisch.

<table>
<tr>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-clock.svg" alt="Uhr mit Datum" width="180">
<br><b>Uhr</b>
<br>Zeit und Datum
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-dial.svg" alt="Zifferblatt ohne Zeiger" width="180">
<br><b>Zifferblatt</b>
<br>ganz ohne Zeiger
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-face.svg" alt="Lumis Gesicht" width="180">
<br><b>Gesicht</b>
<br>schaut umher und blinzelt
</td>
</tr>
</table>

<table>
<tr>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-binary.svg" alt="Binäruhr aus Punkten" width="180">
<br><b>Binär</b>
<br>für Tüftler
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-segment.svg" alt="Digitaluhr aus Segmenten" width="180">
<br><b>Segment</b>
<br>wie früher am Wecker
</td>
<td align="center" valign="top" width="283">
<img src="guide/images/screen-lumi.svg" alt="Lumi als ganze Figur" width="180">
<br><b>Lumi</b>
<br>als ganze Figur
</td>
</tr>
</table>

<table>
<tr>
<td align="center" valign="top" width="425">
<img src="guide/images/screen-timer.svg" alt="Timer mit orangem Ring, noch sieben Minuten" width="180">
<br><b>Ein Timer läuft</b>
<br>Der Ring wird kürzer, die Restzeit steht in der Mitte.
</td>
<td align="center" valign="top" width="425">
<img src="guide/images/screen-value.svg" alt="21,5 Grad als große Zahl auf dem Display" width="180">
<br><b>Ein Messwert ist gefragt</b>
<br>„Wie warm ist es im Bad?“ Die Zahl steht groß da.
</td>
</tr>
</table>

Nach kurzer Zeit ohne Berührung geht das Display ganz aus. Nachts leuchtet also nichts.

<a name="hinweis-bei-ereignis"></a>

## Frag ihn doch mal

| Du sagst | Dafür brauchst du |
|---|---|
| „Schalte das Licht im Bad aus“ | nichts weiter, das kann Home Assistant schon |
| „Stell einen Pizza-Timer auf zehn Minuten“ | nichts weiter |
| „Wie wird das Wetter morgen um 14 Uhr?“ | [Wetter auf Nachfrage](guide/blueprints.de.md#wetter-auf-nachfrage-lokal) |
| „Spiele das Album Mensch in der Küche“ | [Musik abspielen](guide/blueprints.de.md#musik-abspielen-lokal) |
| „Wo ist mein braunes Filament?“ | [PixxelSpool](https://github.com/pixxelhoff/PixxelSpool), so [richtest du es ein](guide/blueprints.de.md#pixxelvoice-filament-erfragen-lokal) |
| „Mach das Licht in fünf Minuten aus“ | [Verzögerte Aktionen](guide/blueprints.de.md#verzögerte-aktionen-nicht-lokal) und ein KI-Modell |

Lumi meldet sich auch von selbst, wenn du möchtest: Es klingelt, die Waschmaschine
ist fertig, ein Fenster steht offen. Dafür gibt es
[fertige Blueprints](guide/blueprints.de.md) zum Anklicken.

## Welcher Lumi passt zu dir?

<table>
<tr>
<td align="center" valign="top" width="425">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="guide/images/voice-dark.svg">
<img src="guide/images/voice-light.svg" alt="Lumi mit rundem Display" width="150">
</picture>
<br><b>Mit Display</b>
<br>Gesicht, Uhr und Timer auf einem runden Touchscreen. Ein fertiges Board, nichts zu löten.
<br><br><a href="https://lumi-family.github.io/lumi-voice/#lumi">Teile ansehen und flashen</a>
</td>
<td align="center" valign="top" width="425">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="guide/images/no-display-dark.svg">
<img src="guide/images/no-display-light.svg" alt="Lumi ohne Display, mit LED-Ring" width="150">
</picture>
<br><b>Ohne Display</b>
<br>Ein LED-Ring zeigt, was er tut, und ist nebenbei eine Lampe. Zum Selbstverdrahten.
<br><br><a href="https://lumi-family.github.io/lumi-voice/#lumi-devkit">Teile ansehen und flashen</a>
<br><a href="https://lumi-family.github.io/lumi-voice/#lumi-radar">Mit Präsenzmelder</a>
</td>
</tr>
</table>

## In drei Schritten startklar

1. **Flashen.** Board per USB anschließen, die [Flash-Seite](https://lumi-family.github.io/lumi-voice/) in Chrome
   oder Edge öffnen und den Fragen folgen.
2. **Ins WLAN bringen.** Danach fragt dieselbe Seite nach deinem WLAN.
3. **Zu Home Assistant hinzufügen.** Lumi erscheint unter *Einstellungen → Geräte &
   Dienste*. Den Schlüssel, nach dem gefragt wird, zeigt die Flash-Seite an.

Updates bietet dir danach Home Assistant an. Alles Weitere, auch zur Sicherheit im
Heimnetz und zur Beta, steht in der [Einrichtung](guide/setup.de.md).

<a name="gehäuse-zusammenbauen"></a>

## Ein Zuhause für Lumi

<p align="center">
<a href="guide/enclosure.de.md"><img src="stl/images/lumi-enclosure.png" alt="Gehäuse von vorn mit Lumis Gesicht und von hinten" width="400"></a>
</p>

Für den Lumi mit Display gibt es ein Gehäuse zum Ausdrucken:
[Druckdateien und Bauanleitung](guide/enclosure.de.md).

## Anleitungen

| | |
|---|---|
| **[Einrichtung](guide/setup.de.md)** | Hardware, WLAN, Home Assistant, Sicherheit, Updates und Beta |
| **[Bedienung](guide/usage.de.md)** | Alle Einstellungen, Gesten, Timer und das Wake Word „Hey Lumi“ |
| **[Blueprints](guide/blueprints.de.md)** | Wetter, Musik, Hinweise, Ansagen und eigene Aktionen |
| **[Gehäuse](guide/enclosure.de.md)** | Druckdateien und Zusammenbau |
| **[Für Entwickler](guide/development.de.md)** | Aufbau des Repos und Herkunft |

## Mitmachen

Ich habe Lumi mit Claude Code für mein eigenes Zuhause gebaut und freue mich, wenn
er auch bei dir einzieht. Fehler, Ideen und Kritik sind [willkommen](https://github.com/lumi-family/lumi-voice/issues).

**Dein Display oder deine Sprache fehlt?** Schreib mir ein
[Issue](https://github.com/lumi-family/lumi-voice/issues/new):

- **Ein weiteres Display:** fertige ESP32-Boards oder Bausätze mit eingebautem Display. Ein
  Link zum Produkt und ein Foto der Platine helfen.
- **Eine weitere Displaysprache:** Das Datum gibt es bisher auf Englisch, Deutsch und Französisch. Ein
  Beispiel, wie man bei dir ein Datum schreibt, genügt. Das ändert nur die Anzeige: Unsere
  [Blueprints](guide/blueprints.de.md) funktionieren nur auf Deutsch und Englisch.

Mehr von Lumi findest du bei der [Lumi-Familie](https://github.com/lumi-family).

<sub>Code: [MIT](LICENSE) · Töne: [CC BY 4.0](firmware/sounds/README.md) · Wake Word „Hey Lumi“: [CC BY-NC 4.0](firmware/wake_words/README.md), nicht kommerziell</sub>
