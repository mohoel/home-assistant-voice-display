# Aufhängerbild und Video

Rendert `lumi-voice-still.webp` und `lumi-voice.webp` aus dem echten Gehäuse (`stl/`) und den Bildern der Firmware (`firmware/images/`). Braucht Python 3.13 mit `bpy` (Blender) und `pillow`, dazu Google Chrome und `webp`.

```bash
mkdir -p schirm video
python schirm.py && python film.py && python rendern.py
cwebp -q 88 aufhaenger.png -o ../lumi-voice-still.webp
img2webp -loop 0 -lossy -q 92 -m 6 -d 83 video/*.png -o ../lumi-voice.webp
```
