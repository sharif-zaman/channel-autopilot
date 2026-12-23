"""Turn each scene's narration into a WAV file.

TTS_ENGINE=piper   (default) uses the Piper CLI with the voice model at $PIPER_MODEL.
TTS_ENGINE=silent  makes silent audio of a plausible length. For testing the pipeline only.
"""
import os
import subprocess
import sys

from common import config, outdir, spec

vid = sys.argv[1]
s = spec(vid)
audio = outdir(vid) / "audio"
audio.mkdir(exist_ok=True)
engine = os.environ.get("TTS_ENGINE", "piper")
wps = float(config().get("test_words_per_second", 2.6))

for i, scene in enumerate(s["scenes"]):
    text = " ".join(scene["narration"].split())
    wav = audio / f"scene-{i:02d}.wav"
    if engine == "silent":
        secs = max(2.0, len(text.split()) / wps)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                        "-i", "anullsrc=r=22050:cl=mono", "-t", f"{secs:.2f}", str(wav)], check=True)
    else:
        model = os.environ["PIPER_MODEL"]
        subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", str(wav)],
                       input=text, text=True, check=True)
    print("narrated", wav.name)
