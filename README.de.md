🇩🇪 Deutsch · [🇬🇧 English](README.md)

# Lumi Voice 🎙️

**Ein Home Assistant Voice Satellite mit Gesicht.**

ESPHome-Firmware, vor allem für den **Waveshare ESP32-S3-Touch-AMOLED-1.75**: ein
rundes 466×466-AMOLED mit Touchscreen und Lautsprecher. Statt eines
blinkenden LED-Rings zeigt Lumi auf dem Display, was gerade passiert —
zuhören, nachdenken, antworten —, wahlweise mit einem kleinen animierten
Gesicht. Es gibt Lumi auch [ohne Display](#varianten), mit LED-Ring und auf
Wunsch mit Präsenzmelder.

## Inhaltsverzeichnis

- [Kennenlernen](#kennenlernen)
- [Features](#features)
  - [Sprachsteuerung](#sprachsteuerung)
  - [Statusanzeige](#statusanzeige)
  - [Standby-Seiten](#standby-seiten)
  - [Timer](#timer)
  - [Display-Verhalten](#display-verhalten)
  - [Firmware-Updates](#firmware-updates)
- [Varianten](#varianten)
- [Einrichtung](#einrichtung)
- [Bedienung](#bedienung)
- [Blueprints](#blueprints)
  - [Hinweis bei Ereignis](#hinweis-bei-ereignis)
  - [Benachrichtigungen und Stimmungen](#benachrichtigungen-und-stimmungen)
  - [Ansage bei Ereignis](#ansage-bei-ereignis)
  - [Wetter auf Nachfrage (lokal)](#wetter-auf-nachfrage-lokal)
  - [Musik abspielen (lokal)](#musik-abspielen-lokal)
  - [PixxelVoice: Filament erfragen (lokal)](#pixxelvoice-filament-erfragen-lokal)
  - [Freie Wetterfragen (nicht lokal)](#freie-wetterfragen-nicht-lokal)
  - [Musikwunsch (nicht lokal)](#musikwunsch-nicht-lokal)
  - [Verzögerte Aktionen (nicht lokal)](#verzögerte-aktionen-nicht-lokal)
- [Aufbau des Repos](#aufbau-des-repos)
- [Hintergrund](#hintergrund)
- [Lizenz](#lizenz)

## Kennenlernen

Lumi wacht beim Wake Word auf: ein blaues Mikrofon-Icon atmet. Beim
Nachdenken laufen drei Punkte als Welle, bei der Antwort schlägt ein grüner
Äqualizer aus. Fragt Lumi zurück ("Welches Licht meinst du?" — engl. "Which
light do you mean?"), erscheint statt des Mikrofons ein Fragezeichen —
sofort klar, ob das Gerät zuhört oder auf eine Antwort wartet.

Wer mag, gibt Lumi ein Gesicht: zwei Augen und ein Mund, die im Leerlauf
umherblicken, blinzeln und gelegentlich die Zunge herausstrecken — und
dieselbe Mimik auch beim Zuhören, Denken und Antworten tragen. Wer es
schlicht mag, bekommt eine große Standby-Uhr oder ein zeigerloses
Zifferblatt. Läuft ein Timer, zählt ein Ring am Bildschirmrand die Restzeit
ab, sichtbar auf jeder Seite.

Bedient wird Lumi ausschließlich über Home Assistant — keine eigene
Bedienseite, keine Cloud, keine App. Auf dem Touchscreen weckt Antippen das
Display, blendet die Standby-Ansicht aus oder bricht einen laufenden
Sprachvorgang ab, Wischen nach links oder rechts wechselt auf Wunsch zwischen
den Standby-Seiten, und Tipp sowie Doppeltipp lassen sich zusätzlich als
Events für eigene Automationen nutzen. **Orientation**, **Standby Page**, **Wake Word
Engine**, **Microphone Muted** und Helligkeit sind ganz normale
Home-Assistant-Entities (die Entity-Namen selbst sind englisch, unabhängig
von der HA-Spracheinstellung — siehe [Bedienung](#bedienung)).

Wie eine Anfrage verarbeitet wird — vollständig lokal (Whisper, Piper) oder
über ein Sprachmodell wie Claude als Konversationsagent — entscheidet allein
die [Assist-Pipeline](https://www.home-assistant.io/voice_control/) in Home
Assistant und braucht keine Anpassung an der Firmware.

Ich habe dieses Tool für meinen eigenen Gebrauch und meine Bedürfnisse mit Claude Code geschrieben. Ich würde mich freuen, wenn es auch anderen Personen gefällt und Ihr es einsetzt. Wenn jemand mehr Ahnung von Code hat, freue ich mich auf Anmerkungen, Kritik und Ergänzungen. Viel Spaß mit Lumi!

## Features

### Sprachsteuerung
- Wake Word lokal (`micro_wake_word`) oder über Home Assistant — per Entity umschaltbar, ohne Neustart
- Eigenes deutsches Wake Word **„Hey Lumi“** neben Okay Nabu, Hey Jarvis und Hey Mycroft — ab Werk bleibt Okay Nabu aktiv
- **Recognized Text** und **Response** erscheinen als Text-Sensoren in Home Assistant
- Akustische Bestätigung immer: normalerweise die gesprochene Antwort, bei stummer Ausführung ein kurzer Ton
- Rückfragen zeigen ein Fragezeichen statt des Mikrofons
- Fehler sind optisch unterscheidbar: nicht verstanden, Home Assistant nicht erreichbar, echter Fehler
- Antippen bricht einen laufenden Sprachvorgang ab
- Keine Automation nötig — läuft direkt aus der Firmware

### Statusanzeige
- Jede Phase ein farbcodiertes Element in der Bildschirmmitte: atmendes Mikrofon (Zuhören), Punktwelle (Verarbeitung), Äqualizer (Antwort), Icon (Fehler/Stumm/nicht bereit)
- Messwerte ("Wie warm ist es im Bad?" — engl. "How warm is it in the bathroom?") erscheinen als große Zahl mit Einheit, kurze Bestätigungen ("Eingeschaltet" — engl. "Turned on") als Haken — erkannt per Heuristik über den Antworttext, setzt die eingebaute Intent-Erkennung voraus (bei einem LLM-Konversationsagenten bleibt es beim Äqualizer)
- Enthält die Antwort das Wort „Nacht" (z. B. das eigene „Gute Nacht"-Skript), erscheint auf der Gesicht-Seite statt des grünen Hakens eine Schlafmütze — sonst wie jede andere Bestätigung. **Diese Erkennung (das Wort „Nacht" ebenso wie die Bestätigungswörter „eingeschaltet"/„gestellt"/… und die Messwert-Einheiten „Grad"/„Prozent"/…) sucht ausschließlich nach deutschen Wörtern im Antworttext** — sie hängt an der Sprache der eigenen Assist-Pipeline, nicht an der Displaysprache der Entities. Läuft die Pipeline auf Englisch, bleibt es bei Messwerten und Bestätigungen beim Äqualizer, weil die englischen Antworttexte diese deutschen Wörter nicht enthalten.

### Standby-Seiten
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

### Timer
- Ring am Bildschirmrand, sichtbar auf jeder Seite — im Standby tritt der Countdown an die Stelle der Uhr
- Sticht die gewählte Standby-Seite aus, solange er läuft; während eines Sprachvorgangs bleibt es bei **Face** oder **Lumi**
- Am Ende klingelt es fünf Sekunden lang und eine Glocke erscheint; Antippen beendet beides vorher
- Abbrechen per Sprache ("Timer abbrechen") — kein Bedienelement am Gerät
- Restzeit und Name des nächstfälligen Timers stehen auch als Text-Sensoren in Home Assistant, für Dashboards oder Automationen
- Jede Änderung an einem Timer geht zusätzlich als Ereignis `esphome.assist_timer` an Home Assistant (`aktion`: `started`, `updated`, `cancelled` oder `finished`, dazu `timer_id`, `name`, `total`, `left`, `aktiv`)
- Mit der Aktion `esphome.<gerätename>_hide_timer` blendet Home Assistant einen Timer (`timer_id`) auf dem Gerät aus: Er läuft weiter, wird aber nicht angezeigt und klingelt nicht

### Display-Verhalten
- Standby heißt aus: nach einstellbarer Zeit ohne Berührung schaltet sich der Bildschirm komplett ab (auch bei Stummschaltung oder Verbindungsabbruch — das Statusicon erscheint beim Wechsel, blendet aus und zeigt sich beim Antippen erneut)
- Getrennte Helligkeitsstufen für den Standby (**Standby Brightness**) und aktive Zustände (**Display Brightness** bei Zuhören, Verarbeitung, Antwort, Ergebnis, Fehler, Hinweis und klingelndem Timer) — der Sprung ist selbst das Zeichen
- Tipp und Doppeltipp lösen ein Event in Home Assistant aus
- **Orientation**, **Standby Page**, **Microphone Muted**, Wake Word und Helligkeit als Entities

### Firmware-Updates
Erscheinen unter *Einstellungen → Geräte → Updates* wie bei jeder anderen
Home-Assistant-Integration — ein Klick installiert, kein Rechner nötig. Das
WLAN bleibt dabei erhalten, weil es nie Teil des Firmware-Images war.

## Varianten

Lumi Voice gibt es in drei Varianten. Sprachsteuerung, Timer und Updates
funktionieren in allen gleich.

| Variante | Das bekommst du | Das brauchst du |
|---|---|---|
| [**Mit Display**](https://lumi-family.github.io/lumi-voice/#lumi) | Lumis Gesicht, Uhr und Timer auf einem runden Touchscreen | Ein fertiges Waveshare-Board mit Display, Mikrofon und Lautsprecher |
| [**Ohne Display**](https://lumi-family.github.io/lumi-voice/#lumi-devkit) | Ein LED-Ring zeigt, was Lumi gerade tut, und dient nebenbei als Lampe | Ein ESP32-S3-Board, Mikrofon, Verstärker mit Lautsprecher und LED-Ring |
| [**Ohne Display, mit Präsenzmelder**](https://lumi-family.github.io/lumi-voice/#lumi-radar) | Dasselbe, und Home Assistant weiß zusätzlich, ob jemand im Raum ist | Dieselben Teile und ein Radarmodul |

Die [Flash-Seite](https://lumi-family.github.io/lumi-voice/) stellt ein paar Fragen und zeigt
danach die genauen Teile, die Verkabelung und die passende Firmware.

**Der LED-Ring** atmet beim Zuhören blau, läuft beim Verarbeiten orange um und
bei der Antwort grün. In Home Assistant ist er außerdem eine gewöhnliche
RGB-Lampe (**LED Ring**). Was in diesem README zu Display, Touch und
Standby-Seiten steht, gilt nur für die Variante mit Display.

**Der Präsenzmelder** erscheint in Home Assistant als Belegungssensor.
Reichweite und Empfindlichkeit stellst du ebenfalls dort ein (**Radar Max Move
Distance Gate**, **Radar Max Still Distance Gate** und die Schwellen je Gate).

## Einrichtung

### Hardware

Dieser Abschnitt gilt für die Variante mit Display. Teile und Verkabelung der
anderen stehen auf der [Flash-Seite](https://lumi-family.github.io/lumi-voice/).

Du brauchst nur den **Waveshare ESP32-S3-Touch-AMOLED-1.75**. Display und
Mikrofone sitzen auf dem Board, der Lautsprecher wird eingesteckt, gelötet
wird nichts.

> **Bekanntes Problem: Board-Revision Rev1.1.** Auf der Revision Rev1.1
> des Standard-Boards (SKU 31261) erscheint das Bild derzeit nach links
> verschoben, mit einem hellen Streifen am rechten Rand. Die Ursache wird
> noch in
> [Issue #39](https://github.com/lumi-family/lumi-voice/issues/39)
> untersucht. Andere Boards laufen mit derselben Firmware ohne dieses
> Problem.

#### Gehäuse (optional)

<p align="center">
<img src="stl/images/lumi-enclosure.png" alt="Darstellung des Gehäuses von vorn mit Lumis Gesicht und von hinten mit Schalllöchern und Kabelöffnung" width="420">
</p>

Ein Gehäuse aus einem Stück für den 3D-Drucker. Ein gewöhnliches USB-C-Kabel
kommt von unten hinein, der Stecker darf bis etwa 20 mm breit, 11,5 mm dick und
32 mm lang sein.

Es gibt zwei Fassungen, je nachdem, ob dein Board in einem schwarzen Case
steckt. Ihre Teile lassen sich nicht mischen.

**Dein Board hat das schwarze Case (Ø 51 mm)**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure.stl"><img src="stl/images/part-enclosure.png" alt="Gehäuse" width="200"></a>
<br><b>Gehäuse</b>
<br>57 × 100 × 38 mm
<br><a href="stl/lumi-enclosure.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-latch.stl"><img src="stl/images/part-latch.png" alt="Riegel für den Lautsprecher" width="200"></a>
<br><b>Riegel für den Lautsprecher</b>
<br>23 × 10 × 9 mm
<br><a href="stl/lumi-enclosure-latch.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-latch.stl">Herunterladen</a>
</td>
</tr>
</table>

**Dein Board hat kein Case**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case-test-ring.stl"><img src="stl/images/part-no-case-test-ring.png" alt="Prüfring" width="200"></a>
<br><b>Prüfring</b>
<br><i>Zuerst drucken</i><br>53 × 53 × 13 mm
<br><a href="stl/lumi-enclosure-no-case-test-ring.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-test-ring.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case.stl"><img src="stl/images/part-no-case-enclosure.png" alt="Gehäuse" width="200"></a>
<br><b>Gehäuse</b>
<br>55 × 98 × 38 mm
<br><a href="stl/lumi-enclosure-no-case.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="stl/lumi-enclosure-no-case-latch.stl"><img src="stl/images/part-no-case-latch.png" alt="Riegel für den Lautsprecher" width="200"></a>
<br><b>Riegel für den Lautsprecher</b>
<br>23 × 10 × 11 mm
<br><a href="stl/lumi-enclosure-no-case-latch.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-latch.stl">Herunterladen</a>
</td>
</tr>
</table>

#### Gehäuse zusammenbauen

**Du brauchst:** 3 Schrauben M2 × 12 mit höchstens 3,6 mm breitem Kopf,
einen Lautsprecher bis 30,3 × 20 × 6,75 mm mit MX1.25-Stecker (2-polig) und
am besten vier flache Gummifüße.

**Drucken:** Die Teile liegen schon richtig, die Rückwand des Gehäuses auf
dem Druckbett. PLA, 0,2 mm Schichthöhe, 4 Wände, 40 % Füllung, keine
Stützen. Gehäuse und Riegel brauchen zusammen etwa 60 g.

**Vorher prüfen**

- **Bildausrichtung:** Im Gehäuse zeigt USB-C nach unten. Dreh das Bild vor
  dem Einbau mit der Entity **Orientation** (90 oder 270), bis es so richtig
  herum steht.
- **Kabel:** Steck dein USB-C-Kabel ins offene Board. Sehr dicke Stecker
  können am schwarzen Case oder an der Glaskante anstoßen.
- **Mit Case:** Rückdeckel abschrauben und die zwei Gummitasten mit einer
  Pinzette herausziehen. Die drei Messingbolzen sollten 10 mm hinter der
  Vorderkante des schwarzen Rings enden (nicht ab Glas gemessen).
- **Ohne Case:** Leg das Board in den Prüfring. Das Glas muss ohne Druck
  hineinpassen, die drei Bolzen müssen auf den Auflagen sitzen und über den
  Löchern liegen.

PWR, BOOT und der SD-Slot sind im fertigen Gerät nicht erreichbar.

**Einbauen**

1. Lautsprecher von vorne ins Fach legen, Membran zu den Schalllöchern.
   Etwa 1 mm nach oben versetzt einlegen und dann nach unten hinter die
   Lippe schieben.
2. Riegel darüber eindrücken. Das Lautsprecherkabel als Zugentlastung durch
   die enge Gasse im Riegel führen. Kommt es an der langen Seite heraus,
   führst du es stattdessen im S um die zwei Stifte.
3. Überschüssiges Kabel ins offene Fach rechts legen und etwa 45 mm bis zum
   Stecker frei lassen. Es darf nicht auf den drei Säulen liegen.
4. Kabel in die Buchse **SPK** stecken, nicht in **BAT**.
5. Board mit USB-C nach unten von vorne einsetzen, bis es auf den drei
   Säulen liegt. Ohne Case das Glas mit drei Papierstreifen in der Fuge
   mittig ausrichten.
6. Die drei Schrauben von hinten ansetzen und reihum handfest anziehen. Sie
   greifen nur etwa 1,4 mm tief, also nicht mit Kraft. Papierstreifen
   danach herausziehen.
7. Gummifüße aufkleben, USB-C-Kabel von unten einstecken und nach hinten
   herausführen. Leg es locker hin: Das Gehäuse ist leicht, ein kräftiger
   Zug am Kabel kippt es nach hinten.

**Öffnen:** USB-C-Kabel abziehen, Schrauben lösen und das Board mit einem
stumpfen 2-mm-Stift durch die Schraubenlöcher reihum nach vorne schieben.

### 1. Firmware flashen

Geflasht wird im Browser, ganz ohne Terminal:
[lumi-family.github.io/lumi-voice](https://lumi-family.github.io/lumi-voice/)
per [ESP Web Tools](https://esphome.github.io/esp-web-tools/) über Web
Serial in Chrome/Edge — Variante wählen, Board per USB anschließen, Button
klicken, fertig.

Direkt danach fragt [Improv Wi-Fi](https://www.improv-wifi.com/) über
dieselbe USB-Verbindung nach dem eigenen WLAN. Wird das übersprungen, öffnet
das Gerät ersatzweise einen Hotspot mit Captive Portal zum Eintragen der
Zugangsdaten. Diese landen im Flash-Speicher des Geräts, nicht im
Firmware-Image, und überstehen deshalb jedes spätere Update.

Meldet sich das Board nicht: **BOOT** halten, **RESET** kurz drücken,
**BOOT** loslassen (Download-Modus).

### 2. In Home Assistant einbinden

Das Gerät meldet sich per mDNS unter dem Namen seiner Firmware (etwa `lumi`)
und taucht unter *Einstellungen →
Geräte & Dienste* als ESPHome-Gerät auf. Beim Hinzufügen fragt Home
Assistant nach einem Verschlüsselungscode — ein fester, nicht geheimer
Platzhalter (steht auch auf der Flash-Seite im Akkordeon „Nach dem
Flashen"), von Hand einzutragen:

```
Bw1nT2P6zfBP++xn1gTvfloJweHwPrXXRj0I01RdKZk=
```

> **Hinweis zur Sicherheit:** Jedes Lumi nutzt genau diesen
> veröffentlichten Schlüssel und dasselbe veröffentlichte OTA-Passwort.
> Wer **in deinem Heimnetz** ist, kann sich deshalb mit dem Gerät
> verbinden oder eine andere Firmware aufspielen. Aus dem Internet ist
> nichts erreichbar. Ist dir das für dein Netz zu offen, baust du die
> Firmware selbst mit einer eigenen `firmware/secrets.yaml` (eigener
> Schlüssel, eigenes OTA-Passwort). Updates installierst du dann nicht mehr über
> Home Assistant, denn die brächten die veröffentlichten Platzhalter
> zurück. Jede neue Version baust du stattdessen selbst.

Danach unter *Einstellungen → Sprachassistenten* eine Assist-Pipeline mit
deutschem STT/TTS zuweisen.

### 3. Updates

Ab hier reicht Home Assistant: Neue Firmware-Versionen erscheinen unter
*Einstellungen → Geräte → Updates* mit „Installieren"-Knopf, das Gerät lädt
sie selbst herunter und startet neu — kein Rechner mehr nötig.

### Beta-Programm

Neue Funktionen gibt es für Lumi mit Display zuerst als Beta. Betas können
Fehler enthalten. Wer nicht mitmacht, bekommt nie eine angeboten.

- **Einsteigen über WLAN:** Auf der Geräteseite in Home Assistant unter den
  deaktivierten Entitäten **Install Beta Version** aktivieren und nach etwa
  einer Minute drücken. Den Knopf gibt es ab Version 0.7.0.
- **Einsteigen per USB:** Läuft gerade eine Beta, zeigt die
  [Flash-Seite](https://lumi-family.github.io/lumi-voice/) dafür
  einen eigenen Button. Dabei wird das Gerät gelöscht, das WLAN trägst du
  danach neu ein.
- **Updates:** Weitere Betas kommen wie gewohnt über Home Assistant.
- **Zurück:** **Install Stable Version** auf der Geräteseite drücken. Reagiert
  das Gerät nicht mehr, hilft ein normaler Flash.

Beide Knöpfe starten sofort, ohne Rückfrage. Das WLAN bleibt dabei erhalten.

## Bedienung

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
| **Display Language** | Sprache der Datumszeile auf der Clock-Standby-Seite (`English` oder `German`, Standard `English`). |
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

### Wake Word „Hey Lumi“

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
[`firmware/wake_words/README.md`](firmware/wake_words/README.md).

### Home Assistant Voice Support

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

## Blueprints

Lumi braucht für den normalen Betrieb keine einzige Automation — wer aber
gezielt etwas auf dem Display oder über den Lautsprecher auslösen will oder
Wetter/Timer-Funktionen per Sprache ergänzen möchte, findet hier alle dafür
vorbereiteten Blueprints an einem Ort, im Ordner
[`blueprints/`](blueprints/): importieren, Eingaben ausfüllen, fertig,
statt eigenes YAML zu schreiben. Servicenamen der Lumi-eigenen Aktionen
hängen vom kompilierten Gerätenamen ab (`esphome.<gerätename>_<aktion>`,
z. B. `esphome.lumi_a0d0a8_show_hint`).

### Hinweis bei Ereignis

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
| `mdi:message-badge`, `mdi:voicemail`, `mdi:phone-missed` | Neue Nachricht, Anrufbeantworter, verpasster Anruf (Beta) |
| `mdi:alert`, `mdi:alert-circle` | Warnung |
| `mdi:wifi-off` | Verbindung getrennt |
| `mdi:help` | Frage |
| `mdi:check` | Erledigt |
| `mdi:microphone`, `mdi:microphone-off` | Mikrofon an, Mikrofon aus |

Fehlt ein Icon, lässt es sich ergänzen (Details in
[`firmware/packages/display/ui.yaml`](firmware/packages/display/ui.yaml), Font `font_hint_icon`) — kostet
aber einen Neubau der Firmware.

### Benachrichtigungen und Stimmungen

*Derzeit in der Beta, für Lumi mit Display.* Diese Aktionen brauchen keinen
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

### Ansage bei Ereignis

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
[Bedienung](#bedienung).

### Wetter auf Nachfrage (lokal)

Beantwortet gezielte Wetterfragen ("Wie wird das Wetter morgen um 14 Uhr?" —
engl. "What will the weather be like tomorrow at 2 pm?") mit Icon und
Temperatur auf dem Display. Anders als der Rest der Firmware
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

```
condition: {{ zustand }}
temperature: {{ temperatur }}
unit: {{ einheit }}
```

Ergibt z. B. "Morgen um 14 Uhr ist es bewölkt mit 24 Grad." (engl. "Tomorrow
at 2 pm it's cloudy with 24 degrees.") Funktioniert unabhängig vom
gewählten Konversationsagenten, auch bei einem LLM wie Claude.

### Musik abspielen (lokal)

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

| Medientyp | Beispielsatz (Deutsch) | Beispielsatz (Englisch, mit der [englischen Blueprint-Fassung](#blueprints)) |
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

### PixxelVoice: Filament erfragen (lokal)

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

### Freie Wetterfragen (nicht lokal)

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

### Musikwunsch (nicht lokal)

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

### Verzögerte Aktionen (nicht lokal)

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

## Aufbau des Repos

| Ordner | Inhalt |
|---|---|
| [`firmware/`](firmware/) | Eine Gerätedatei je Variante, dazu `packages/`, Töne und Wake Word |
| [`firmware/packages/common/`](firmware/packages/common/) | Sprachlogik, WLAN, Updates und Einstellwerte aller Varianten |
| [`firmware/packages/display/`](firmware/packages/display/) | Bildschirm, Touch und Oberfläche |
| [`firmware/packages/headless/`](firmware/packages/headless/) | LED-Ring der Varianten ohne Display |
| [`firmware/packages/waveshare/`](firmware/packages/waveshare/), [`devkit/`](firmware/packages/devkit/) | Die beiden Boards |
| [`blueprints/`](blueprints/) | Blueprints für Home Assistant |
| [`stl/`](stl/) | Druckteile für das Gehäuse |
| [`docs/`](docs/) | Flash-Seite und veröffentlichte Firmware |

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

Der Code steht unter der [MIT-Lizenz](LICENSE). Die eingebetteten Klänge in
`firmware/sounds/` haben eine eigene Lizenz (CC BY 4.0) — siehe
[`firmware/sounds/README.md`](firmware/sounds/README.md). Das Wake-Word-Modell „Hey Lumi“ in
`firmware/wake_words/` steht unter CC BY-NC 4.0, ist also nur nicht-kommerziell
nutzbar — siehe [`firmware/wake_words/README.md`](firmware/wake_words/README.md).
