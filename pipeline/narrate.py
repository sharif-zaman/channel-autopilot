"""Turn each scene's narration into a WAV file plus sentence timings (used for captions and animation).

TTS_ENGINE=kokoro  (default) Kokoro-82M (Apache-2.0) through kokoro-onnx. Needs KOKORO_MODEL and KOKORO_VOICES paths.
TTS_ENGINE=piper   Piper CLI with the voice model at $PIPER_MODEL. Fallback only.
TTS_ENGINE=silent  silent audio of a plausible length. For testing the pipeline only.

Env: KOKORO_VOICE (default am_eric), KOKORO_SPEED (default 1.0).
Output: out/<id>/audio/scene-NN.wav and scene-NN.json, a list of {text, start, end} per sentence.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

from common import config, outdir, spec

SR = 24000
GAP = 0.22  # seconds of silence between sentences

# Words the voice would read badly. Keys are matched as whole words.
SPOKEN = {
    "MCP": "M C P", "LLM": "L L M", "LLMs": "L L Ms", "JSON": "Jason", "RAG": "rag", "BPE": "B P E",
    "API": "A P I", "TTS": "T T S", "JVM": "J V M", "SQL": "sequel", "CSV": "C S V", "AI": "A I",
    "int8": "int eight", "float32": "float thirty two", "jqwik": "jay kwik",
}


def spoken(text):
    for k, v in SPOKEN.items():
        text = re.sub(rf"\b{re.escape(k)}\b", v, text)
    return text


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def write_wav(path, samples, sr):
    import soundfile as sf
    sf.write(str(path), samples, sr)


def main():
    vid = sys.argv[1]
    s = spec(vid)
    audio = outdir(vid) / "audio"
    audio.mkdir(exist_ok=True)
    engine = os.environ.get("TTS_ENGINE", "kokoro")
    wps = float(config().get("test_words_per_second", 2.6))
    kokoro = None
    if engine == "kokoro":
        from kokoro_onnx import Kokoro
        kokoro = Kokoro(os.environ["KOKORO_MODEL"], os.environ["KOKORO_VOICES"])
    voice = os.environ.get("KOKORO_VOICE", "am_eric")
    speed = float(os.environ.get("KOKORO_SPEED", "1.0"))

    for i, scene in enumerate(s["scenes"]):
        sents = sentences(" ".join(scene["narration"].split()))
        pieces, timing, t = [], [], 0.0
        for sent in sents:
            if engine == "silent":
                n = max(1.0, len(sent.split()) / wps)
                data, sr = np.zeros(int(n * SR), dtype="float32"), SR
            elif engine == "kokoro":
                data, sr = kokoro.create(spoken(sent), voice=voice, speed=speed, lang="en-us")
                data = np.asarray(data, dtype="float32")
            else:
                tmp = audio / "tmp.wav"
                subprocess.run([sys.executable, "-m", "piper", "-m", os.environ["PIPER_MODEL"], "-f", str(tmp)],
                               input=spoken(sent), text=True, check=True)
                import soundfile as sf
                data, sr = sf.read(str(tmp), dtype="float32")
            if sr != SR:
                import soundfile as sf  # noqa: F401  (resample with ffmpeg-free linear interpolation)
                data = np.interp(np.linspace(0, len(data), int(len(data) * SR / sr), endpoint=False),
                                 np.arange(len(data)), data).astype("float32")
            dur = len(data) / SR
            timing.append({"text": sent, "start": round(t, 3), "end": round(t + dur, 3)})
            pieces.append(data)
            pieces.append(np.zeros(int(GAP * SR), dtype="float32"))
            t += dur + GAP
        samples = np.concatenate(pieces[:-1]) if pieces else np.zeros(SR, dtype="float32")
        write_wav(audio / f"scene-{i:02d}.wav", samples, SR)
        (audio / f"scene-{i:02d}.json").write_text(json.dumps(timing))
        print("narrated", f"scene-{i:02d}", f"{len(samples) / SR:.1f}s")


if __name__ == "__main__":
    main()
