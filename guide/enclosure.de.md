[← Lumi Voice](../README.de.md) · 🇩🇪 Deutsch · [🇬🇧 English](enclosure.md)

# Gehäuse

<p align="center">
<img src="../stl/images/lumi-enclosure.png" alt="Darstellung des Gehäuses von vorn mit Lumis Gesicht und von hinten mit Schalllöchern und Kabelöffnung" width="420">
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
<a href="../stl/lumi-enclosure.stl"><img src="../stl/images/part-enclosure.png" alt="Gehäuse" width="200"></a>
<br><b>Gehäuse</b>
<br>57 × 100 × 38 mm
<br><a href="../stl/lumi-enclosure.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-latch.stl"><img src="../stl/images/part-latch.png" alt="Riegel für den Lautsprecher" width="200"></a>
<br><b>Riegel für den Lautsprecher</b>
<br>23 × 10 × 9 mm
<br><a href="../stl/lumi-enclosure-latch.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-latch.stl">Herunterladen</a>
</td>
</tr>
</table>

**Dein Board hat kein Case**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case-test-ring.stl"><img src="../stl/images/part-no-case-test-ring.png" alt="Prüfring" width="200"></a>
<br><b>Prüfring</b>
<br><i>Zuerst drucken</i><br>53 × 53 × 13 mm
<br><a href="../stl/lumi-enclosure-no-case-test-ring.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-test-ring.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case.stl"><img src="../stl/images/part-no-case-enclosure.png" alt="Gehäuse" width="200"></a>
<br><b>Gehäuse</b>
<br>55 × 98 × 38 mm
<br><a href="../stl/lumi-enclosure-no-case.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case.stl">Herunterladen</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case-latch.stl"><img src="../stl/images/part-no-case-latch.png" alt="Riegel für den Lautsprecher" width="200"></a>
<br><b>Riegel für den Lautsprecher</b>
<br>23 × 10 × 11 mm
<br><a href="../stl/lumi-enclosure-no-case-latch.stl">3D-Ansicht</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-latch.stl">Herunterladen</a>
</td>
</tr>
</table>

## Zusammenbauen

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
