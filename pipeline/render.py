"""Build video.mp4 for one video.

Each scene is drawn as a handful of keyframes (code lines appearing, output typing, bars growing, captions changing).
The keyframes are written as PNGs, joined with ffmpeg, and mixed with the narration, quiet music and sound effects.
Also writes captions.srt, timeline.json (used by short.py) and chapters.txt.
"""
import json
import math
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

import audio
from common import ROOT, config, duration, outdir, spec, split_id
from theme import (ACCENT, BG, GREEN, HILITE, MUTED, PANEL, RED, TEXT, WARM, dedent, mix, mono,
                   sans, tokens, wrap)

W, H = 1920, 1080
FPS = 30
CONTENT_BOTTOM = 900          # captions live below this line
vid = sys.argv[1]
s = spec(vid)
cfg = config()
out = outdir(vid)
frames = out / "frames"
frames.mkdir(exist_ok=True)
for old in frames.glob("*.png"):
    old.unlink()
run_text = (outdir(split_id(vid)[0]) / "run.txt").read_text().splitlines()
TONES = {"ok": ACCENT, "warn": WARM, "bad": RED, "good": GREEN}


# ---------- drawing helpers ----------
def canvas():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    name = cfg["channel_name"]
    d.text((W - 96 - d.textlength(name, font=sans(26)), 34), name, font=sans(26), fill=MUTED)
    return img, d


def fit_mono(n_lines, max_chars, box_w, box_h, cap=44):
    size = min(cap, int(box_h / (n_lines * 1.5)), int(box_w / (max_chars * 0.602)))
    return mono(max(size, 18)), max(size, 18)


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def fade_in(img):
    """Three quick keyframes that fade a scene in from the background colour."""
    dark = Image.new("RGB", (W, H), BG)
    return [(0.0, Image.blend(dark, img, 0.35)), (0.06, Image.blend(dark, img, 0.7)), (0.12, img)]


def step_starts(k_count, sents, secs, first=0.35):
    """When each of k_count steps begins: on sentence boundaries when there are enough sentences, else evenly."""
    n = len(sents)
    if k_count <= 1:
        return [first]
    if k_count <= n:
        return [first] + [sents[min(n - 1, round(k * n / k_count))]["start"] for k in range(1, k_count)]
    usable = max(1.0, secs * 0.8 - first)
    return [first + k * usable / k_count for k in range(k_count)]


# ---------- scene drawers: each returns (keyframes, sound effects), times relative to scene start ----------
def sc_title(sc, secs, sents):
    img, d = canvas()
    d.rectangle([96, 330, 112, 640], fill=ACCENT)
    y = 330
    for line in wrap(d, sc["heading"], sans(96, True), 1500):
        d.text((152, y), line, font=sans(96, True), fill=TEXT)
        y += 118
    d.text((152, y + 24), sc["sub"], font=sans(48), fill=MUTED)
    return fade_in(img), [(0.0, "whoosh")]


def parse_markup(text):
    """'a *b c* d' -> [('a', False), ('b', True), ('c', True), ('d', False)]"""
    words, hot = [], False
    for tok in text.split():
        start, end = tok.startswith("*"), tok.endswith("*") and len(tok) > 1
        if start:
            hot = True
        words.append((tok.strip("*"), hot))
        if end:
            hot = False
    return words


def sc_hook(sc, secs, sents):
    fnt = sans(108, True)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    words = parse_markup(sc["text"])
    lines, cur, cur_w, max_w = [], [], 0, 1600
    space = probe.textlength(" ", font=fnt)
    for w, hot in words:
        ww = probe.textlength(w, font=fnt)
        if cur and cur_w + space + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append((w, hot, ww))
        cur_w += ww + (space if len(cur) > 1 else 0)
    lines.append(cur)
    line_h = 140
    top = 380 - (len(lines) * line_h) // 2
    reveal_end = max(2.0, (sents[0]["end"] if sents else secs * 0.6) * 0.9)
    total_chars = sum(len(w) + 1 for w, _ in words)
    t, times = 0.3, []
    for w, _ in words:
        times.append(t)
        t += (reveal_end - 0.3) * (len(w) + 1) / total_chars
    frames_out, sfx = [], []
    base_img, _ = canvas()

    def draw_upto(n_shown, sub_visible):
        img, d = canvas()
        d.rectangle([96, top, 112, top + len(lines) * line_h - 20], fill=ACCENT)
        idx = 0
        for li, ln in enumerate(lines):
            x = 152
            for w, hot, ww in ln:
                if idx < n_shown:
                    d.text((x, top + li * line_h), w, font=fnt, fill=WARM if hot else TEXT)
                x += ww + space
                idx += 1
        if sub_visible and sc.get("sub"):
            d.text((152, top + len(lines) * line_h + 30), sc["sub"], font=sans(46), fill=MUTED)
        return img

    frames_out.append((0.0, draw_upto(0, False)))
    for i, tt in enumerate(times):
        frames_out.append((tt, draw_upto(i + 1, False)))
        if i % 3 == 0:
            sfx.append((tt, "tick"))
    frames_out.append((reveal_end + 0.2, draw_upto(len(words), True)))
    return frames_out, sfx


def sc_bullets(sc, secs, sents):
    items = sc["items"]
    starts = step_starts(len(items), sents, secs, first=0.5)
    frames_out, sfx = [], []
    for k in range(len(items)):
        img, d = canvas()
        d.text((96, 90), sc["heading"], font=sans(68, True), fill=TEXT)
        y = 280
        for i, item in enumerate(items[: k + 1]):
            cur = i == k
            d.rectangle([110, y + 16, 134, y + 40], fill=ACCENT if cur else mix(ACCENT, BG, 0.55))
            d.text((170, y), item, font=sans(54), fill=TEXT if cur else mix(TEXT, BG, 0.3))
            y += 130
        frames_out.append((starts[k], img))
        sfx.append((starts[k], "pop"))
    first = canvas()[0]
    d = ImageDraw.Draw(first)
    d.text((96, 90), sc["heading"], font=sans(68, True), fill=TEXT)
    return [(0.0, first)] + frames_out, sfx


def sc_code(sc, secs, sents):
    src = (ROOT / "videos" / split_id(vid)[0] / "code" / sc["file"]).read_text().splitlines()
    a, b = sc["lines"]
    lines = dedent(src[a - 1:b])
    steps = sc.get("steps")
    if not steps:
        k = max(2, min(5, math.ceil(len(lines) / 4)))
        size = math.ceil(len(lines) / k)
        steps = [[a + i, min(b, a + i + size - 1)] for i in range(0, len(lines), size)]
    starts = step_starts(len(steps), sents, secs)
    fnt, size = fit_mono(len(lines), max(len(x) for x in lines) + 5, W - 96 * 2 - 80, CONTENT_BOTTOM - 150 - 70)
    step_h = int(size * 1.5)

    def draw(upto, hi):
        img, d = canvas()
        d.text((96, 50), sc["caption"], font=sans(46, True), fill=TEXT)
        d.rounded_rectangle([96, 130, W - 96, CONTENT_BOTTOM - 10], radius=16, fill=PANEL)
        y = 130 + 34
        for i, line in enumerate(lines):
            n = a + i
            if n <= upto:
                live = hi[0] <= n <= hi[1]
                if live:
                    d.rectangle([96 + 12, y - 6, W - 96 - 12, y + step_h - 10], fill=HILITE)
                d.text((96 + 30, y), f"{n:>2}", font=fnt, fill=MUTED)
                x = 96 + 30 + int(size * 0.602 * 4)
                for text, colour in tokens(line):
                    d.text((x, y), text, font=fnt, fill=colour if live else mix(colour, PANEL, 0.55))
                    x += d.textlength(text, font=fnt)
            y += step_h
        return img

    frames_out = [(0.0, draw(a - 1, (0, 0)))]
    sfx = []
    for k, (lo, hi_) in enumerate(steps):
        frames_out.append((starts[k], draw(hi_, (lo, hi_))))
        sfx.append((starts[k], "tick"))
    return frames_out, sfx


def sc_output(sc, secs, sents):
    lines = run_text
    if sc.get("only"):  # optional: show only output lines containing one of these strings
        lines = [x for x in run_text if any(k in x for k in sc["only"])] or run_text
    fnt, size = fit_mono(len(lines) + 2, max(len(x) for x in lines) + 3, W - 96 * 2 - 80, CONTENT_BOTTOM - 150 - 70)
    step_h = int(size * 1.5)
    expect = s.get("expect", [])
    header = "$ java " + s["main_class"]

    def draw(typed, shown, hits):
        img, d = canvas()
        d.text((96, 50), sc["heading"], font=sans(46, True), fill=TEXT)
        d.rounded_rectangle([96, 130, W - 96, CONTENT_BOTTOM - 10], radius=16, fill=PANEL)
        y = 130 + 30
        d.text((96 + 40, y), header[:typed], font=fnt, fill=ACCENT)
        y += int(step_h * 1.4)
        for i, line in enumerate(lines[:shown]):
            if i in hits:
                d.rectangle([96 + 20, y - 4, W - 96 - 20, y + step_h - 8], fill=HILITE)
            d.text((96 + 40, y), line, font=fnt, fill=TEXT)
            y += step_h
        return img

    frames_out, sfx, t = [(0.0, draw(0, 0, set()))], [], 0.4
    for c in range(1, len(header) + 1):
        t += 0.035
        frames_out.append((t, draw(c, 0, set())))
    t += 0.4
    span = max(1.0, secs * 0.55 - t)
    gap = span / max(1, len(lines))
    hits = set()
    for i, line in enumerate(lines):
        t_i = t + i * gap
        if any(e in line for e in expect):
            hits.add(i)
            sfx.append((t_i, "ding"))
        else:
            sfx.append((t_i, "tick"))
        frames_out.append((t_i, draw(len(header), i + 1, set(hits))))
    return frames_out, sfx


def sc_statement(sc, secs, sents):
    def draw(bar):
        img, d = canvas()
        d.rectangle([96, 340, 112, 340 + int(300 * bar)], fill=ACCENT)
        d.text((152, 250), sc["heading"].upper(), font=sans(40, True), fill=ACCENT)
        y = 340
        for line in wrap(d, sc["text"], sans(84, True), 1560):
            d.text((152, y), line, font=sans(84, True), fill=TEXT)
            y += 108
        return img
    return fade_in(draw(1.0)), [(0.0, "whoosh")]


def sc_bars(sc, secs, sents):
    series = sc["series"]
    labels = [it[0] for it in series[0]["items"]]
    vmax = float(sc.get("max") or max(v for sr in series for _, v in sr["items"]))
    fmt = sc.get("fmt", "{:,.0f}")
    tones = sc.get("tones", [])
    starts = step_starts(len(series), sents, secs, first=0.5)
    left, right = 120, W - 360
    row_h = min(130, (CONTENT_BOTTOM - 300) // len(labels))

    def draw(values, caption):
        img, d = canvas()
        d.text((96, 60), sc["heading"], font=sans(60, True), fill=TEXT)
        d.text((96, 150), caption, font=sans(38), fill=ACCENT)
        y = 270
        lab_w = max(d.textlength(lb, font=sans(42)) for lb in labels) + 30
        for i, lb in enumerate(labels):
            d.text((left, y + 10), lb, font=sans(42), fill=TEXT)
            x0 = left + lab_w
            full = right - x0
            w = int(full * min(1.0, values[i] / vmax))
            colour = TONES.get(tones[i], ACCENT) if i < len(tones) else ACCENT
            d.rounded_rectangle([x0, y, x0 + full, y + row_h - 30], radius=10, fill=PANEL)
            if w > 0:
                d.rounded_rectangle([x0, y, x0 + max(w, 8), y + row_h - 30], radius=10, fill=colour)
            d.text((x0 + max(w, 8) + 20, y + 8), fmt.format(values[i]), font=sans(42, True), fill=TEXT)
            y += row_h
        return img

    zero = [0.0] * len(labels)
    frames_out = [(0.0, draw(zero, series[0].get("caption", "")))]
    sfx, prev = [], zero
    for k, sr in enumerate(series):
        target = [v for _, v in sr["items"]]
        for j in range(1, 13):
            f = ease(j / 12)
            frames_out.append((starts[k] + j * 0.07, draw([p + (q - p) * f for p, q in zip(prev, target)], sr.get("caption", ""))))
        sfx.append((starts[k], "whoosh"))
        prev = target
    return frames_out, sfx


def sc_flow(sc, secs, sents):
    nodes = [n if isinstance(n, dict) else {"text": n} for n in sc["nodes"]]
    n = len(nodes)
    gap = 70
    bw = (W - 192 - gap * (n - 1)) // n
    bh, cy = 330, 440
    loop = sc.get("loop", False)
    starts = step_starts(n, sents, secs, first=0.5)
    fnt = sans(38 if n >= 5 else 46, True)
    sub_f = sans(30 if n >= 5 else 34)

    def draw(active):
        img, d = canvas()
        d.text((96, 60), sc["heading"], font=sans(60, True), fill=TEXT)
        for i, nd in enumerate(nodes):
            x = 96 + i * (bw + gap)
            tone = TONES.get(nd.get("tone", "ok"), ACCENT)
            if i == active:
                d.rounded_rectangle([x, cy - bh // 2, x + bw, cy + bh // 2], radius=18, fill=HILITE, outline=tone, width=6)
                tcol = TEXT
            elif i < active:
                d.rounded_rectangle([x, cy - bh // 2, x + bw, cy + bh // 2], radius=18, fill=PANEL, outline=mix(tone, BG, 0.45), width=3)
                tcol = mix(TEXT, BG, 0.2)
            else:
                d.rounded_rectangle([x, cy - bh // 2, x + bw, cy + bh // 2], radius=18, fill=PANEL, outline=mix(MUTED, BG, 0.5), width=2)
                tcol = mix(TEXT, BG, 0.65)
            lines = wrap(d, nd["text"], fnt, bw - 40)
            sub_lines = wrap(d, nd["sub"], sub_f, bw - 40) if nd.get("sub") else []
            total = len(lines) * 56 + (len(sub_lines) * 42 + 14 if sub_lines else 0)
            y = cy - total // 2
            for ln in lines:
                d.text((x + bw // 2 - d.textlength(ln, font=fnt) / 2, y), ln, font=fnt, fill=tcol)
                y += 56
            y += 14
            for ln in sub_lines:
                d.text((x + bw // 2 - d.textlength(ln, font=sub_f) / 2, y), ln, font=sub_f, fill=mix(MUTED, BG, 0.1) if i <= active else mix(MUTED, BG, 0.6))
                y += 42
            if i < n - 1:
                ax = x + bw + 8
                col = ACCENT if i < active else mix(MUTED, BG, 0.5)
                d.line([ax, cy, ax + gap - 20, cy], fill=col, width=5)
                d.polygon([(ax + gap - 8, cy), (ax + gap - 28, cy - 12), (ax + gap - 28, cy + 12)], fill=col)
        if loop:
            x_last, x_first = 96 + (n - 1) * (bw + gap) + bw // 2, 96 + bw // 2
            yb = cy + bh // 2
            col = ACCENT if active >= n - 1 else mix(MUTED, BG, 0.5)
            d.line([x_last, yb + 6, x_last, yb + 110, x_first, yb + 110, x_first, yb + 24], fill=col, width=5, joint="curve")
            d.polygon([(x_first, yb + 8), (x_first - 12, yb + 30), (x_first + 12, yb + 30)], fill=col)
            if sc.get("loop_label"):
                d.text(((x_first + x_last) / 2 - d.textlength(sc["loop_label"], font=sans(32)) / 2, yb + 124),
                       sc["loop_label"], font=sans(32), fill=col)
        if sc.get("note") and active >= n - 1:
            d.text((96, CONTENT_BOTTOM - 80), sc["note"], font=sans(44, True), fill=WARM)
        return img

    frames_out = [(0.0, draw(-1))]
    sfx = []
    for i in range(n):
        frames_out.append((starts[i], draw(i)))
        sfx.append((starts[i], "pop" if nodes[i].get("tone") != "bad" else "ding"))
    return frames_out, sfx


DRAW = {"title": sc_title, "hook": sc_hook, "bullets": sc_bullets, "code": sc_code, "output": sc_output,
        "statement": sc_statement, "bars": sc_bars, "flow": sc_flow}


# ---------- captions ----------
def caption_chunks(sents, offset, max_words=8):
    chunks = []
    for sent in sents:
        words = sent["text"].split()
        n = max(1, math.ceil(len(words) / max_words))
        per = math.ceil(len(words) / n)
        parts = [" ".join(words[i:i + per]) for i in range(0, len(words), per)]
        total = sum(len(p) for p in parts)
        t = sent["start"]
        for p in parts:
            dur = (sent["end"] - sent["start"]) * len(p) / total
            chunks.append((offset + t, offset + t + dur, p))
            t += dur
    return chunks


def caption_overlay(text):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    fnt = sans(46, True)
    lines = wrap(d, text, fnt, 1560)
    box_h = len(lines) * 62 + 30
    y0 = (CONTENT_BOTTOM + H) // 2 - box_h // 2 + 10
    widest = max(d.textlength(ln, font=fnt) for ln in lines)
    d.rounded_rectangle([W / 2 - widest / 2 - 30, y0, W / 2 + widest / 2 + 30, y0 + box_h], radius=18, fill=(8, 10, 14, 200))
    for i, ln in enumerate(lines):
        d.text((W / 2 - d.textlength(ln, font=fnt) / 2, y0 + 14 + i * 62), ln, font=fnt, fill=(255, 255, 255, 255))
    return ov


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


# ---------- assemble ----------
scenes_out, all_chunks, sfx_events, timeline = [], [], [], []
voice_parts, T = [], 0.0
for i, sc in enumerate(s["scenes"]):
    wav = out / "audio" / f"scene-{i:02d}.wav"
    sents = json.loads((out / "audio" / f"scene-{i:02d}.json").read_text())
    data, sr = sf.read(str(wav), dtype="float32")
    pad = float(sc.get("pad", 0.45))
    secs = len(data) / sr + pad
    kfs, sfx = DRAW[sc["kind"]](sc, secs, sents)
    kfs = sorted(kfs, key=lambda x: x[0])
    scenes_out.append((T, secs, kfs))
    all_chunks += caption_chunks(sents, T)
    sfx_events += [(T + at, name) for at, name in sfx]
    voice_parts.append((T, data))
    timeline.append({"kind": sc["kind"], "start": round(T, 3), "end": round(T + secs, 3),
                     "label": sc.get("heading") or sc.get("caption") or f"Part {i + 1}"})
    T += secs
total = T + 0.8

# Breakpoints: every keyframe, every caption change, every scene end.
points = {0.0, total}
for t0, secs, kfs in scenes_out:
    points.update(t0 + t for t, _ in kfs)
    points.add(t0 + secs)
for a, b, _ in all_chunks:
    points.update([a, b])
points = sorted(p for p in points if p < total)
overlays = {}
concat, last_key, n_png = [], None, 0
for idx, p in enumerate(points):
    end = points[idx + 1] if idx + 1 < len(points) else total
    if end - p < 1e-3:
        continue
    scene = next(sc for sc in reversed(scenes_out) if sc[0] <= p + 1e-6)
    t0, secs, kfs = scene
    kf_i = max(i for i, (t, _) in enumerate(kfs) if t0 + t <= p + 1e-6) if any(t0 + t <= p + 1e-6 for t, _ in kfs) else 0
    cap = next((c for c in all_chunks if c[0] - 1e-6 <= p < c[1] - 1e-6), None)
    key = (id(scene), kf_i, cap[2] if cap else None)
    if key != last_key:
        img = kfs[kf_i][1]
        if cap:
            if cap[2] not in overlays:
                overlays[cap[2]] = caption_overlay(cap[2])
            img = Image.alpha_composite(img.convert("RGBA"), overlays[cap[2]]).convert("RGB")
        path = frames / f"f{n_png:05d}.png"
        img.save(path, compress_level=1)
        n_png += 1
        last_key = key
        concat.append([path, end - p])
    else:
        concat[-1][1] += end - p

with open(out / "concat.txt", "w") as f:
    for path, dur in concat:
        f.write(f"file '{path.resolve()}'\nduration {dur:.4f}\n")
    f.write(f"file '{concat[-1][0].resolve()}'\n")

# Audio: narration + quiet music + sound effects.
SR = audio.SR
mix_track = np.zeros(int(total * SR) + SR, dtype="float32")
for t0, data in voice_parts:
    i = int(t0 * SR)
    mix_track[i:i + len(data)] += data
mix_track = mix_track[: int(total * SR)]
mix_track += audio.music(total)[: len(mix_track)] * 0.10
mix_track += audio.sfx_track(sfx_events, total)[: len(mix_track)] * 0.30
sf.write(str(out / "mix.wav"), mix_track, SR)

subprocess.run([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(out / "concat.txt"),
    "-i", str(out / "mix.wav"), "-vf", f"fps={FPS},format=yuv420p",
    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
    "-shortest", str(out / "video.mp4")], check=True)

# Subtitles file (kept for Shorts), timeline and chapters.
with open(out / "captions.srt", "w") as f:
    for n, (a, b, text) in enumerate(all_chunks, 1):
        f.write(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{text}\n\n")
(out / "timeline.json").write_text(json.dumps({"total": round(total, 3), "scenes": timeline}))

chapters = []  # (start, label); scenes shorter than 10 seconds join the chapter before them
for sc in timeline:
    if not chapters:
        chapters.append([sc["start"], "Intro" if sc["kind"] == "hook" else sc["label"], sc["end"]])
    elif sc["end"] - sc["start"] < 10:
        chapters[-1][2] = sc["end"]
    else:
        chapters.append([sc["start"], sc["label"], sc["end"]])
(out / "chapters.txt").unlink(missing_ok=True)
if len(chapters) >= 3 and all(c[2] - c[0] >= 10 for c in chapters):
    rows = [f"{int(a // 60)}:{int(a % 60):02d} {name}" for a, name, _ in chapters]
    (out / "chapters.txt").write_text("\n".join(rows) + "\n")
print(f"Rendered video.mp4, {total:.0f} seconds, {len(timeline)} scenes, {n_png} still images")
