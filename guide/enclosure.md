[← Lumi Voice](../README.md) · 🇬🇧 English · [🇩🇪 Deutsch](enclosure.de.md)

# Enclosure

<p align="center">
<img src="../stl/images/lumi-enclosure.png" alt="Illustration of the enclosure from the front with Lumi's face and from the back with the speaker holes and cable opening" width="420">
</p>

A one-piece, 3D-printed enclosure that takes an ordinary USB-C cable from
below. The plug can be up to about 20 mm wide, 11.5 mm thick and 32 mm long.

There are two versions, depending on whether your board came in a black case.
Their parts can't be mixed.

**Your board has the black case (Ø 51 mm)**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure.stl"><img src="../stl/images/part-enclosure.png" alt="Enclosure" width="200"></a>
<br><b>Enclosure</b>
<br>57 × 100 × 38 mm
<br><a href="../stl/lumi-enclosure.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-latch.stl"><img src="../stl/images/part-latch.png" alt="Speaker latch" width="200"></a>
<br><b>Speaker latch</b>
<br>23 × 10 × 9 mm
<br><a href="../stl/lumi-enclosure-latch.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-latch.stl">Download</a>
</td>
</tr>
</table>

**Your board has no case**

<table>
<tr>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case-test-ring.stl"><img src="../stl/images/part-no-case-test-ring.png" alt="Test ring" width="200"></a>
<br><b>Test ring</b>
<br><i>Print this first</i><br>53 × 53 × 13 mm
<br><a href="../stl/lumi-enclosure-no-case-test-ring.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-test-ring.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case.stl"><img src="../stl/images/part-no-case-enclosure.png" alt="Enclosure" width="200"></a>
<br><b>Enclosure</b>
<br>55 × 98 × 38 mm
<br><a href="../stl/lumi-enclosure-no-case.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case.stl">Download</a>
</td>
<td align="center" valign="top" width="283">
<a href="../stl/lumi-enclosure-no-case-latch.stl"><img src="../stl/images/part-no-case-latch.png" alt="Speaker latch" width="200"></a>
<br><b>Speaker latch</b>
<br>23 × 10 × 11 mm
<br><a href="../stl/lumi-enclosure-no-case-latch.stl">3D view</a> · <a href="https://github.com/lumi-family/lumi-voice/raw/main/stl/lumi-enclosure-no-case-latch.stl">Download</a>
</td>
</tr>
</table>

## Assembly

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
