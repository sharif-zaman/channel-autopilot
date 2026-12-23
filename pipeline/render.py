"""Draw one frame per scene, pair it with the narration, and join everything into video.mp4."""
import subprocess
import sys

from PIL import Image, ImageDraw

from common import ROOT, config, duration, outdir, spec
from theme import (ACCENT, BG, HILITE, MUTED, PANEL, TEXT, WARM, dedent, mono,
                   sans, tokens, wrap)

W, H = 1920, 1080
vid = sys.argv[1]
s = spec(vid)
cfg = config()
out = outdir(vid)
frames = out / "frames"
clips = out / "clips"
frames.mkdir(exist_ok=True)
clips.mkdir(exist_ok=True)
run_text = (out / "run.txt").read_text().splitlines()


def canvas():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((96, H - 70), cfg["channel_name"], font=sans(28), fill=MUTED)
    return img, d


def fit_mono(n_lines, max_chars, box_w, box_h, cap=44):
    size = min(cap, int(box_h / (n_lines * 1.5)), int(box_w / (max_chars * 0.602)))
    return mono(max(size, 18)), max(size, 18)


def title(sc):
    img, d = canvas()
    d.rectangle([96, 330, 112, 640], fill=ACCENT)
    y = 330
    for line in wrap(d, sc["heading"], sans(96, True), 1500):
        d.text((152, y), line, font=sans(96, True), fill=TEXT)
        y += 118
    d.text((152, y + 24), sc["sub"], font=sans(48), fill=MUTED)
    return img


def bullets(sc):
    img, d = canvas()
    d.text((96, 110), sc["heading"], font=sans(68, True), fill=TEXT)
    y = 300
    for item in sc["items"]:
        d.rectangle([110, y + 16, 134, y + 40], fill=ACCENT)
        d.text((170, y), item, font=sans(54), fill=TEXT)
        y += 130
    return img


def code(sc):
    img, d = canvas()
    d.text((96, 70), sc["caption"], font=sans(46, True), fill=TEXT)
    src = (ROOT / "videos" / vid / "code" / sc["file"]).read_text().splitlines()
    a, b = sc["lines"]
    lines = dedent(src[a - 1:b])
    d.rounded_rectangle([96, 160, W - 96, H - 120], radius=16, fill=PANEL)
    fnt, size = fit_mono(len(lines), max(len(x) for x in lines) + 5, W - 96 * 2 - 80, H - 120 - 160 - 60)
    step = int(size * 1.5)
    y = 160 + 40
    for i, line in enumerate(lines):
        d.text((96 + 30, y), f"{a + i:>2}", font=fnt, fill=MUTED)
        x = 96 + 30 + int(size * 0.602 * 4)
        for text, colour in tokens(line):
            d.text((x, y), text, font=fnt, fill=colour)
            x += d.textlength(text, font=fnt)
        y += step
    return img


def output(sc):
    img, d = canvas()
    d.text((96, 70), sc["heading"], font=sans(46, True), fill=TEXT)
    d.rounded_rectangle([96, 160, W - 96, H - 120], radius=16, fill=PANEL)
    lines = run_text
    fnt, size = fit_mono(len(lines) + 2, max(len(x) for x in lines) + 3, W - 96 * 2 - 80, H - 120 - 160 - 60)
    step = int(size * 1.5)
    y = 160 + 36
    d.text((96 + 40, y), "$ java " + s["main_class"], font=fnt, fill=ACCENT)
    y += int(step * 1.4)
    for line in lines:
        if any(e in line for e in s.get("expect", [])):
            d.rectangle([96 + 20, y - 4, W - 96 - 20, y + step - 8], fill=HILITE)
        d.text((96 + 40, y), line, font=fnt, fill=TEXT)
        y += step
    return img


def statement(sc):
    img, d = canvas()
    d.text((152, 250), sc["heading"].upper(), font=sans(40, True), fill=ACCENT)
    y = 340
    for line in wrap(d, sc["text"], sans(84, True), 1560):
        d.text((152, y), line, font=sans(84, True), fill=TEXT)
        y += 108
    return img


DRAW = {"title": title, "bullets": bullets, "code": code, "output": output, "statement": statement}

concat, starts, labels, t = [], [], [], 0.0
for i, sc in enumerate(s["scenes"]):
    png = frames / f"scene-{i:02d}.png"
    DRAW[sc["kind"]](sc).save(png)
    wav = out / "audio" / f"scene-{i:02d}.wav"
    secs = duration(wav) + 0.6
    clip = clips / f"scene-{i:02d}.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(png),
        "-i", str(wav), "-af", "apad=pad_dur=0.6", "-t", f"{secs:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100", str(clip)], check=True)
    concat.append(f"file '{clip.resolve()}'")
    starts.append(t)
    labels.append(sc.get("heading") or sc.get("caption") or f"Part {i + 1}")
    t += secs

(out / "concat.txt").write_text("\n".join(concat) + "\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                "-i", str(out / "concat.txt"), "-c", "copy", str(out / "video.mp4")], check=True)

# YouTube chapters need 3 or more entries, the first at 0:00, each at least 10 seconds long.
gaps = [b - a for a, b in zip(starts, starts[1:] + [t])]
if len(starts) >= 3 and all(g >= 10 for g in gaps):
    rows = [f"{int(a // 60)}:{int(a % 60):02d} {name}" for a, name in zip(starts, labels)]
    (out / "chapters.txt").write_text("\n".join(rows) + "\n")
print(f"Rendered video.mp4, {t:.0f} seconds, {len(starts)} scenes")
