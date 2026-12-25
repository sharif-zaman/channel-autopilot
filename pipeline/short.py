"""Cut a vertical Short (hook + output + takeaway) from a rendered video. Writes out/<id>/short.mp4."""
import json
import re
import subprocess
import sys
import textwrap

from common import outdir, spec

vid = sys.argv[1]
s = spec(vid)
out = outdir(vid)
tl = json.loads((out / "timeline.json").read_text())["scenes"]
hook = next(x for x in tl if x["kind"] == "hook")
output = next(x for x in tl if x["kind"] == "output")
last = tl[-1]
segs = [hook, output, last]

# 1. Cut and join the three segments (16:9), cropping off the caption band.
parts = []
for i, sg in enumerate(segs):
    p = out / f"short-part{i}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{sg['start']:.3f}", "-to", f"{sg['end']:.3f}",
                    "-i", str(out / "video.mp4"), "-vf", "crop=1920:900:0:0", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "21", "-c:a", "aac", "-ar", "44100", str(p)], check=True)
    parts.append(p)
(out / "short-list.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
joined = out / "short-16x9.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(out / "short-list.txt"),
                "-c", "copy", str(joined)], check=True)

# 2. Retime the captions onto the Short's own timeline.
def parse(t):
    h, m, rest = t.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def fmt(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


blocks = re.split(r"\n\n+", (out / "captions.srt").read_text().strip())
offset, rows = 0.0, []
for sg in segs:
    for b in blocks:
        _, times, text = b.split("\n", 2)
        a, z = (parse(x) for x in times.split(" --> "))
        if a >= sg["start"] - 1e-3 and z <= sg["end"] + 1e-3:
            rows.append((a - sg["start"] + offset, z - sg["start"] + offset, text))
    offset += sg["end"] - sg["start"]
with open(out / "short.srt", "w") as f:
    for n, (a, z, text) in enumerate(rows, 1):
        f.write(f"{n}\n{fmt(a)} --> {fmt(z)}\n{text}\n\n")

# 3. Place on a vertical canvas with a headline on top and captions under the picture.
(out / "short-title.txt").write_text("\n".join(textwrap.wrap(s["title"], 22)))
(out / "short-cta.txt").write_text("Full video on the channel\nMore Java and AI explainers")
font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
vf = (
    "[0:v]scale=1080:-2[v];color=c=0x11161c:s=1080x1920[bg];[bg][v]overlay=0:(H-h)/2-60:shortest=1[a];"
    f"[a]drawtext=fontfile={font}:textfile={out / 'short-title.txt'}:fontsize=64:fontcolor=white:x=60:y=220:line_spacing=14[b];"
    f"[b]drawtext=fontfile={font}:textfile={out / 'short-cta.txt'}:fontsize=40:fontcolor=0x3fc1c9:x=60:y=1640:line_spacing=12[c];"
    f"[c]subtitles='{out / 'short.srt'}':force_style='FontName=DejaVu Sans,Bold=1,FontSize=13,"
    "PrimaryColour=&HFFFFFF&,OutlineColour=&H000000&,BorderStyle=1,Outline=2,Alignment=2,MarginV=85'[out]"
)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-filter_complex", vf, "-map", "[out]", "-map", "0:a",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "copy",
                str(out / "short.mp4")], check=True)
for p in parts + [joined]:
    p.unlink()
print("Short saved:", out / "short.mp4")
