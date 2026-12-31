#!/usr/bin/env python3
"""Leitet die Oberflaeche fuer 360x360 aus der fuer 466x466 ab.

    python3 tools/ui_360.py           schreibt packages/waveshare-185c/ui.yaml
                                      und packages/waveshare-185c/sizes.yaml
    python3 tools/ui_360.py --check   prueft nur, ob beide aktuell sind

Quelle sind packages/display/ui.yaml und packages/common/substitutions.yaml.
Dort aendern, danach dieses Skript laufen lassen, nie die Ergebnisse von Hand.

Pixelwerte stehen an drei Stellen, jede hat ihren eigenen Weg:
  - Substitutions: Liste SIZES
  - LVGL-Eigenschaften im YAML: Liste KEYS
  - Zahlen in Lambdas: Liste LAMBDA, mit erwarteter Anzahl. Passt eine Stelle
    nicht mehr, bricht das Skript ab, statt sie still zu uebergehen.
"""
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI = ROOT / "packages/display/ui.yaml"
SUBST = ROOT / "packages/common/substitutions.yaml"
OUT_UI = ROOT / "packages/waveshare-185c/ui.yaml"
OUT_SIZES = ROOT / "packages/waveshare-185c/sizes.yaml"
F = 360 / 466


def px(value):
    """Skaliert eine Laenge; was sichtbar war, bleibt mindestens 1 px."""
    n = float(value)
    if n == 0:
        return 0
    return int(math.copysign(max(1, math.floor(abs(n) * F + 0.5)), n))


SIZES = """
mic_lift dot_size dot_size_max dot_gap dot_lift bar_width bar_gap bar_size_min
bar_size_max result_divider_width result_divider_height result_gap
result_unit_letter_space result_value_font_size weather_icon_font_size
timer_ring_size timer_ring_width timer_font_size timer_part_width
timer_colon_width timer_part_offset timer_hour_shift dial_radius dial_mark_len
dial_num_radius face_eye_w face_eye_h face_eye_radius face_eye_dx face_eye_dy
face_mouth_w face_mouth_h face_mouth_h_max face_mouth_radius face_mouth_dy
face_mouth_o_w face_mouth_o_h face_mouth_o_radius face_mouth_w_grin
face_mouth_h_grin face_mouth_w_lachen face_mouth_h_lachen
face_mouth_radius_lachen face_curve_d face_smile_dy face_frown_dy face_tongue_w
face_tongue_h face_tongue_dy face_cap_band_w face_cap_band_h
face_cap_band_radius face_cap_band_dy face_cap_pom_d face_cap_pom_radius
face_cap_pom_dx face_cap_pom_dy face_glow lumi_eye_w lumi_eye_h lumi_eye_dx
lumi_eye_dy lumi_happy_dy lumi_smile_dy lumi_frown_dy lumi_mouth_dy
lumi_mouth_w lumi_mouth_h swipe_min_distance
""".split()
# Substitutions mit Zahlenwert, die keine Laengen sind.
NOT_SIZES = re.compile(
    r"^(phase_|color_)|_opa(_min)?$|_steps$|^lumi_night_"
)

KEYS = ("x y width height radius size line_width arc_width shadow_width").split()

LAMBDA = [  # (alt, neu, Anzahl)
    # Kurzanzeige (notify)
    ("font, 0, 0, 380,", f"font, 0, 0, {px(380)},", 2),
    ("glyph != nullptr ? 126 : 0", f"glyph != nullptr ? {px(110) + px(16)} : 0", 1),
    ("-(hoehe + 16) / 2", f"-(hoehe + {px(16)}) / 2", 1),
    # Gesicht: Blick, Mund, Marotten
    ("tx = 34.0f * seite; ty = -26.0f;", f"tx = {px(34)}.0f * seite; ty = {px(-26)}.0f;", 1),
    ("talk_h = 8.0f + wuerfel(35);", f"talk_h = {px(8)}.0f + wuerfel({px(35)});", 1),
    ("(30 + wuerfel(56))", f"({px(30)} + wuerfel({px(56)}))", 1),
    ("(16 + wuerfel(33))", f"({px(16)} + wuerfel({px(33)}))", 1),
    ("cosf(a) * 100.0f", f"cosf(a) * {px(100)}.0f", 1),
    ("sinf(a) * 56.0f", f"sinf(a) * {px(56)}.0f", 1),
    ("-70.0f * qseite", f"{px(-70)}.0f * qseite", 1),
    ("? 70.0f * qseite", f"? {px(70)}.0f * qseite", 1),
    ("tx = 26.0f * qseite; ty = -8.0f;", f"tx = {px(26)}.0f * qseite; ty = {px(-8)}.0f;", 1),
    ("tmdy = ${face_mouth_dy} - 6;", f"tmdy = ${{face_mouth_dy}} - {px(6)};", 1),
    ("tmdy = ${face_mouth_dy} - 8;", f"tmdy = ${{face_mouth_dy}} - {px(8)};", 2),
    ("(int8_t) wuerfel(9) - 4", "(int8_t) wuerfel(7) - 3", 2),
    ("tmw = 150;", f"tmw = {px(150)};", 2),
    ("? 14 : 0)", f"? {px(14)} : 0)", 1),
    ("tx = 26; ty = -8;", f"tx = {px(26)}; ty = {px(-8)};", 1),
    ("tmw = 90;", f"tmw = {px(90)};", 3),
    ("tx = 0; ty = 20;", f"tx = 0; ty = {px(20)};", 1),
    # Lumi als Figur
    ("tx = 24; ty = -12;", f"tx = {px(24)}; ty = {px(-12)};", 1),
    ("talk = 12 + wuerfel(32);", f"talk = {px(12)} + wuerfel({px(32)});", 1),
    ("tx = wuerfel(49) - 24; ty = wuerfel(17) - 8;",
     f"tx = wuerfel({2 * px(24) + 1}) - {px(24)}; ty = wuerfel({2 * px(8) + 1}) - {px(8)};", 1),
    ("mw = 45; tmh = 50; ty = -8;", f"mw = {px(45)}; tmh = {px(50)}; ty = {px(-8)};", 1),
    ("% 2 ? 40 : 28;", f"% 2 ? {px(40)} : {px(28)};", 1),
    ("mw = 45; ty = -8;", f"mw = {px(45)}; ty = {px(-8)};", 1),
    ("tmh = 50; }\n", f"tmh = {px(50)}; }}\n", 1),
    ("tr = 0.55f; tx = 14;", f"tr = 0.55f; tx = {px(14)};", 1),
    ("tr = 0.7f; ty = 7;", f"tr = 0.7f; ty = {px(7)};", 1),
]


def dial_line(match):
    """Rechnet einen Strich des Zifferblatts neu, statt gerundete Werte zu runden."""
    i, style = int(match[2]), match[3]
    a = math.radians(i * 6)
    ux, uy = math.sin(a), -math.cos(a)
    r, length = px(218), px(16 if style == "h" else 7)
    rund = lambda v: int(math.copysign(math.floor(abs(v) + 0.5), v)) if abs(v) >= 0.5 else 0
    w, h = rund(length * abs(ux)), rund(length * abs(uy))
    x2, y2 = (w if ux > 0 else 0), (h if uy > 0 else 0)
    return (f"{match[1]}- line: {{id: dial_t{i:02d}, styles: [dial_st_{style}], "
            f"x: {rund(r * ux)}, y: {rund(r * uy)}, width: {max(w, 1)}, height: {max(h, 1)}, "
            f"points: [[{w - x2}, {h - y2}], [{x2}, {y2}]]}}")


def make_ui(text):
    for old, new, count in LAMBDA:
        found = text.count(old)
        if found != count:
            sys.exit(f"ui.yaml: {old!r} {found}x gefunden, {count}x erwartet. "
                     "LAMBDA in tools/ui_360.py anpassen.")
        text = text.replace(old, new)

    text, n = re.subn(
        r"^( *)- line: \{id: dial_t(\d\d), styles: \[dial_st_([hm])\],.*\}$",
        dial_line, text, flags=re.M)
    if n != 60:
        sys.exit(f"ui.yaml: {n} Striche im Zifferblatt gefunden, 60 erwartet.")

    out, in_lambda = [], None
    for line in text.split("\n"):
        indent = len(line) - len(line.lstrip())
        if in_lambda is not None and line.strip() and indent <= in_lambda:
            in_lambda = None
        if in_lambda is None:
            # Kommentare nennen die Masse der grossen Fassung, also weglassen.
            if line.lstrip().startswith("#"):
                continue
            if re.search(r"!lambda \|-\s*$|lambda: \|-\s*$", line):
                in_lambda = indent
            elif "- line: {id: dial_t" not in line:
                line = re.sub(
                    rf"(?<![\w$])({'|'.join(KEYS)}): (-?\d+)(?=[\s,}}]|$)",
                    lambda m: f"{m[1]}: {px(m[2])}", line)
                line = re.sub(r"(resize: )(\d+)x(\d+)",
                              lambda m: f"{m[1]}{px(m[2])}x{px(m[3])}", line)
                line = re.sub(r"(?<=\S) # .*$", "", line)
        out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
    return ("# Erzeugt von tools/ui_360.py aus packages/display/ui.yaml, nicht von Hand aendern.\n"
            "# Oberflaeche fuer 360x360. Kommentare und Begruendungen stehen in der Quelle.\n\n"
            + text)


def make_sizes(text):
    values = dict(re.findall(r'^([a-z]\w*): "(-?\d+)"', text, flags=re.M))
    for key in SIZES:
        if key not in values:
            sys.exit(f"substitutions.yaml: {key} fehlt. SIZES in tools/ui_360.py anpassen.")
    for key in values:
        if key not in SIZES and not NOT_SIZES.search(key):
            sys.exit(f"substitutions.yaml: {key} ist neu. In tools/ui_360.py unter SIZES "
                     "oder NOT_SIZES einordnen.")
    rows = "".join(f'{key}: "{px(values[key])}"\n' for key in SIZES)
    return ("# Erzeugt von tools/ui_360.py aus packages/common/substitutions.yaml,\n"
            "# nicht von Hand aendern. Masse fuer 360x360.\n" + rows)


def main():
    results = {OUT_UI: make_ui(UI.read_text()), OUT_SIZES: make_sizes(SUBST.read_text())}
    if "--check" in sys.argv:
        stale = [p.name for p, t in results.items() if not p.exists() or p.read_text() != t]
        if stale:
            sys.exit(f"Veraltet: {', '.join(stale)}. python3 tools/ui_360.py ausfuehren.")
        print("360er-Oberflaeche ist aktuell")
        return
    for path, content in results.items():
        path.write_text(content)
        print(path.relative_to(ROOT))


main()
