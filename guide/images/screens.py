"""Zeichnet Lumis Bildschirme fuer die Anleitung, nach den Massen der Firmware.

    pip install fonttools
    python3 guide/images/screens.py <Ordner mit den Figtree-Schriften>

Die Schriften legt ESPHome beim Bauen unter firmware/.esphome/font/ ab.
"""
import re, sys
from math import cos, radians, sin
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HIER = Path(__file__).resolve().parent
SCHRIFT = {w: TTFont(next(Path(sys.argv[1]).glob(f"Figtree@{w}@*.ttf"))) for w in (500, 600, 700)}
GESICHT, BLAU, GELB, GRUEN, ORANGE, UHR = "#cfeeff", "#03a9f4", "#ffc107", "#4caf50", "#ff9800", "#ff9f4d"


def text(t, x, y, px, farbe="#fff", w=700, extra="", weit=0):
    """Text als Pfade, mittig um (x, y); so braucht das Bild keine Schrift."""
    f = SCHRIFT[w]; g, c, m = f.getGlyphSet(), f.getBestCmap(), px / f["head"].unitsPerEm
    n = [g[c[ord(z)]] for z in t]; breit = sum(q.width * m + weit for q in n) - weit
    hoch = f["OS/2"].sCapHeight * m; p, s = x - breit / 2, ""
    for q in n:
        pen = SVGPathPen(g); q.draw(pen)
        s += f'<path transform="translate({p:.1f} {y+hoch/2:.1f}) scale({m:.4f} {-m:.4f})" d="{pen.getCommands()}"/>'
        p += q.width * m + weit
    return f'<g fill="{farbe}"{extra}>{s}</g>'


def eck(x, y, b, h, r, f, extra=""):
    return f'<rect x="{x-b/2}" y="{y-h/2}" width="{b}" height="{h}" rx="{r}" fill="{f}"{extra}/>'


def bild(name, inhalt, css=""):
    ruhe = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    (HIER / f"screen-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-250 -250 500 500" width="500" height="500">'
        f'<style>{css}{ruhe}</style><clipPath id="r"><circle r="233"/></clipPath>'
        f'<circle r="246" fill="#2b3036"/><circle r="233" fill="#000"/><g clip-path="url(#r)">{inhalt}</g></svg>\n')


def gesicht(farbe, mund, css="", augen=""):
    a = "".join(eck(v * 61, -71, 82, 132, 20, farbe, ' class="auge"') for v in (-1, 1))
    return f'<g{augen}>{a}</g>{mund}'


AUGE = ".auge{transform-box:fill-box;transform-origin:center;animation:zu 5s infinite}@keyframes zu{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.06)}}"

bild("value", text("21,5", 0, -30, 150) + eck(0, 58, 47, 2, 1, GRUEN) + text("GRAD", 0, 92, 26, GRUEN, 600, weit=5))
bild("value-en", text("21.5", 0, -30, 150) + eck(0, 58, 47, 2, 1, GRUEN) + text("DEGREES", 0, 92, 26, GRUEN, 600, weit=5))

# --- in Ruhe
bild("clock", text("10:09", 0, -20, 140) + text("Di, 29. Dez", 0, 75, 32, "#9a9a9a", 500))
bild("clock-en", text("10:09", 0, -20, 140) + text("Tue, Dec 29", 0, 75, 32, "#9a9a9a", 500))
z = ""
for i in range(60):
    a = radians(i * 6); stunde, aktiv = i % 5 == 0, i == 9
    l, d, f, o = (20, 4, UHR, 1) if aktiv else (14, 3, "#fff", .8) if stunde else (8, 2, "#fff", .35)
    z += f'<path d="M{sin(a)*(218-l/2):.1f} {-cos(a)*(218-l/2):.1f}L{sin(a)*(218+l/2):.1f} {-cos(a)*(218+l/2):.1f}" stroke="{f}" stroke-width="{d}" opacity="{o}"/>'
for h in range(1, 13):
    a = radians(h * 30); z += text(str(h), sin(a) * 168, -cos(a) * 168, 32, UHR if h == 10 else "#fff", 500, "" if h == 10 else ' opacity=".6"')
bild("dial", z)
bild("face", gesicht(GESICHT, eck(0, 104, 132, 18, 9, GESICHT), augen=' class="blick"'),
     AUGE + ".blick{animation:um 7s ease-in-out infinite}@keyframes um{0%,30%,100%{transform:none}38%,55%{transform:translate(26px,4px)}65%,85%{transform:translate(-24px,-6px)}}")
b = ""
for x, n, v in zip((-160, -108, -26, 26, 108, 160), (2, 4, 3, 4, 3, 4), (1, 0, 0, 9, 3, 6)):
    for k in range(n):
        b += f'<circle cx="{x}" cy="{51-52*k}" r="18" fill="#fff" opacity="{1 if v>>k&1 else .22}"/>'
    b += text(str(v), x, 115, 32, w=500)
bild("binary", b)
SEG = {"0": "abcdef", "1": "bc", "9": "abcdfg"}; ORT = dict(a=(0, -78), b=(31, -39), c=(31, 39), d=(0, 78), e=(-31, 39), f=(-31, -39), g=(0, 0))
b = eck(0, -28, 10, 10, 2, "#fff") + eck(0, 28, 10, 10, 2, "#fff")
for x, v in zip((-145, -59, 59, 145), "1009"):
    for k in SEG[v]:
        b += eck(x + ORT[k][0], ORT[k][1], *((50, 12) if k in "adg" else (12, 60)), 2, "#fff")
bild("segment", b)
u = 2 * 3.14159265 * 222
bild("timer", f'<circle r="222" fill="none" stroke="{ORANGE}" stroke-width="18" stroke-dasharray="{u*.7:.0f} {u:.0f}" transform="rotate(-90)" class="ring"/>' + text("7:00", 0, -15, 110) + text("Pizza", 0, 75, 32, "#9a9a9a", 500),
     f".ring{{animation:ab 12s linear infinite}}@keyframes ab{{from{{stroke-dasharray:{u*.7:.0f} {u:.0f}}}to{{stroke-dasharray:{u*.45:.0f} {u:.0f}}}}}")


def teil(datei, breit, x, y):
    """Ein Bild der Firmware, mittig um (x, y); Kennungen je Datei eindeutig."""
    q = (HIER.parent.parent / "firmware/images" / datei).read_text()
    v = [float(z) for z in re.search(r'viewBox="([^"]+)"', q)[1].split()]; m = breit / v[2]
    i = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", q, flags=re.S); k = datei[5:-4].replace("-", "")
    i = re.sub(r'id="(\w+)"', rf'id="{k}\1"', i); i = re.sub(r"url\(#(\w+)\)", rf"url(#{k}\1)", i)
    return f'<g transform="translate({x-breit/2-v[0]*m:.1f} {y-v[3]*m/2-v[1]*m:.1f}) scale({m:.4f})">{i}</g>'


def roboter(name, licht, miene, css=""):
    schein = f'<radialGradient id="s"><stop stop-color="{licht}" stop-opacity=".9"/><stop offset="1" stop-color="{licht}" stop-opacity="0"/></radialGradient><circle cy="-204" r="70" fill="url(#s)" class="schein"/>'
    bild(name, teil("lumi-wach.svg", 462, 0, -14) + schein + f'<circle cy="-204" r="25" fill="{licht}"/><circle cx="-8" cy="-212" r="8" fill="#fff" opacity=".67"/>' + miene,
         AUGE + ".schein{animation:puls 1.8s ease-in-out infinite}@keyframes puls{50%{opacity:.35}}" + css)


HELL, ROT = "#7fd6ff", "#f44336"
augen = "".join(eck(v * 56, -25, 45, 78, 22, HELL, ' class="auge"') for v in (-1, 1))
laecheln = f'<path d="M-34 44Q0 72 34 44" fill="none" stroke="{HELL}" stroke-width="17" stroke-linecap="round"/>'
roboter("listening", BLAU, augen + laecheln)
roboter("thinking", GELB, f'<g class="blick">{augen}{eck(0, 52, 56, 16, 8, HELL)}</g>',
        ".blick{animation:hin 4s ease-in-out infinite}@keyframes hin{0%,100%{transform:translate(-20px,-10px)}50%{transform:translate(24px,-12px)}}")
roboter("answering", GRUEN, augen + eck(0, 54, 68, 34, 17, HELL, ' class="mund"'),
        ".mund{transform-box:fill-box;transform-origin:center;animation:red .9s ease-in-out infinite}@keyframes red{0%,100%{transform:scale(1,.45)}25%{transform:scale(1,1.1)}50%{transform:scale(1,.7)}75%{transform:scale(1,.5)}}")
roboter("not-understood", ROT, teil("lumi-frage.svg", 96, 0, -6))
roboter("lumi", "#2ba4f5", augen + laecheln, ".schein{display:none}")
