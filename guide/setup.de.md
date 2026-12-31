[← Lumi Voice](../README.de.md) · 🇩🇪 Deutsch · [🇬🇧 English](setup.md)

# Einrichtung

## Hardware

Dieser Abschnitt gilt für die Variante mit Display. Teile und Verkabelung der
anderen stehen auf der [Flash-Seite](https://lumi-family.github.io/lumi-voice/).

Du brauchst nur den **Waveshare ESP32-S3-Touch-AMOLED-1.75**. Display und
Mikrofone sitzen auf dem Board, der Lautsprecher wird eingesteckt, gelötet
wird nichts.

> **Bekanntes Problem: Board-Revision Rev1.1.** Auf der Revision Rev1.1
> des Standard-Boards (SKU 31261) kann am rechten Rand ein schmaler heller
> Streifen (etwa 3 bis 4 mm) sichtbar sein, auch bei ausgeschaltetem
> Display. Alles andere funktioniert normal. Die Ursache ist nicht geklärt,
> Einzelheiten stehen in
> [Issue #39](https://github.com/lumi-family/lumi-voice/issues/39).

## 1. Firmware flashen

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

## 2. In Home Assistant einbinden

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

Wie eine Anfrage verarbeitet wird — vollständig lokal (Whisper, Piper) oder
über ein Sprachmodell wie Claude als Konversationsagent — entscheidet allein
die [Assist-Pipeline](https://www.home-assistant.io/voice_control/) in Home
Assistant und braucht keine Anpassung an der Firmware.

## 3. Updates

Ab hier reicht Home Assistant: Neue Firmware-Versionen erscheinen unter
*Einstellungen → Geräte → Updates* mit „Installieren"-Knopf, das Gerät lädt
sie selbst herunter und startet neu — kein Rechner mehr nötig.

## Beta-Programm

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
