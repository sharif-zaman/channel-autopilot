"""Thumbnail: big headline (words inside *stars* are highlighted) plus a terminal card with real output lines."""
import sys

from PIL import Image, ImageDraw

from common import config, outdir, spec
from theme import ACCENT, BG, MUTED, PANEL, TEXT, WARM, mix, mono, sans

vid = sys.argv[1]
s = spec(vid)
out = outdir(vid)
W, H = 1280, 720
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.rectangle([0, 0, 28, H], fill=ACCENT)

# headline
fnt = sans(112, True)
words, hot = [], False
for tok in s["thumbnail_text"].split():
    if tok.startswith("*"):
        hot = True
    words.append((tok.strip("*"), hot))
    if tok.endswith("*") and len(tok) > 1:
        hot = False
lines, cur, cur_w = [], [], 0
for w, h in words:
    ww = d.textlength(w, font=fnt)
    if cur and cur_w + 28 + ww > 700:
        lines.append(cur)
        cur, cur_w = [], 0
    cur.append((w, h, ww))
    cur_w += ww + (28 if len(cur) > 1 else 0)
lines.append(cur)
y = 110
for ln in lines:
    x = 80
    for w, h, ww in ln:
        d.text((x, y), w, font=fnt, fill=WARM if h else TEXT)
        x += ww + 28
    y += 128
sub = s["thumbnail_sub"]
sf = sans(50, True)
tw = d.textlength(sub, font=sf)
d.rounded_rectangle([80, y + 20, 80 + tw + 50, y + 100], radius=14, fill=ACCENT)
d.text((105, y + 28), sub, font=sf, fill=BG)

# terminal card with real output
run = (out / "run.txt").read_text().splitlines()
pick = [ln for ln in run if any(e in ln for e in s.get("expect", []))] or run
pick = pick[:5]
cx0, cy0, cx1, cy1 = 800, 150, W - 40, 560
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=20, fill=PANEL, outline=mix(ACCENT, BG, 0.4), width=3)
for k, col in enumerate([(232, 104, 104), WARM, (158, 206, 106)]):
    d.ellipse([cx0 + 24 + k * 34, cy0 + 22, cx0 + 44 + k * 34, cy0 + 42], fill=col)
mf = mono(19)
d.text((cx0 + 28, cy0 + 70), "$ java " + s["main_class"], font=mf, fill=ACCENT)
yy = cy0 + 115
for ln in pick:
    ln = ln.strip()
    pick_line = ln
    while d.textlength(ln, font=mf) > cx1 - cx0 - 56 and len(ln) > 8:
        ln = ln[:-2]
    if ln != pick_line:
        ln += "…"
    d.text((cx0 + 28, yy), ln, font=mf, fill=TEXT)
    yy += 52
d.text((80, H - 62), config()["channel_name"], font=sans(28), fill=MUTED)
img.save(out / "thumbnail.png")
print("thumbnail saved")
