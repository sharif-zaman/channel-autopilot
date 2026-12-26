"""Turn a rendered standalone Short script (videos/<id>/short.yaml) into a vertical Short.
Usage: short_solo.py <id>   (after narrate.py/render.py ran for <id>~short). Writes out/<id>/short.mp4."""
import subprocess
import sys
import textwrap

from common import ROOT, outdir, spec

vid = sys.argv[1]
s = spec(vid + "~short")
src = outdir(vid + "~short")
out = outdir(vid)
(out / "short-title.txt").write_text("\n".join(textwrap.wrap(s["title"], 22)))
(out / "short-cta.txt").write_text(s.get("cta", "Full video on the channel\nMore Java and AI explainers").replace("\\n", "\n"))
font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
vf = (
    "[0:v]crop=1920:900:0:0,scale=1080:-2[v];color=c=0x11161c:s=1080x1920[bg];[bg][v]overlay=0:(H-h)/2-60:shortest=1[a];"
    f"[a]drawtext=fontfile={font}:textfile={out / 'short-title.txt'}:fontsize=64:fontcolor=white:x=60:y=220:line_spacing=14[b];"
    f"[b]drawtext=fontfile={font}:textfile={out / 'short-cta.txt'}:fontsize=40:fontcolor=0x3fc1c9:x=60:y=1640:line_spacing=12[c];"
    f"[c]subtitles='{src / 'captions.srt'}':force_style='FontName=DejaVu Sans,Bold=1,FontSize=13,"
    "PrimaryColour=&HFFFFFF&,OutlineColour=&H000000&,BorderStyle=1,Outline=2,Alignment=2,MarginV=85'[out]"
)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src / "video.mp4"), "-filter_complex", vf, "-map", "[out]",
                "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "copy",
                str(out / "short.mp4")], check=True)
print("Standalone Short saved:", out / "short.mp4")
