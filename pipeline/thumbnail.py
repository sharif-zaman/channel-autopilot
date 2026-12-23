"""Fill the thumbnail template with the title text from video.yaml."""
import sys

from PIL import Image, ImageDraw

from common import config, outdir, spec
from theme import ACCENT, BG, MUTED, TEXT, sans, wrap

vid = sys.argv[1]
s = spec(vid)
W, H = 1280, 720
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 40, H], fill=ACCENT)
y = 150
for line in wrap(d, s["thumbnail_text"], sans(124, True), 1060):
    d.text((90, y), line, font=sans(124, True), fill=TEXT)
    y += 150
d.text((90, y + 20), s["thumbnail_sub"], font=sans(62), fill=ACCENT)
d.text((90, H - 70), config()["channel_name"], font=sans(30), fill=MUTED)
img.save(outdir(vid) / "thumbnail.png")
print("thumbnail saved")
