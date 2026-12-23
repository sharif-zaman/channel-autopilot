"""Shared helpers for every pipeline stage."""
import json
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def config():
    return yaml.safe_load((ROOT / "config.yaml").read_text())


def spec(video_id):
    return yaml.safe_load((ROOT / "videos" / video_id / "video.yaml").read_text())


def outdir(video_id):
    d = ROOT / "out" / video_id
    d.mkdir(parents=True, exist_ok=True)
    return d


def state():
    p = ROOT / "state" / "published.json"
    return json.loads(p.read_text()) if p.exists() else {}


def save_state(data):
    (ROOT / "state" / "published.json").write_text(json.dumps(data, indent=2) + "\n")


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(out.strip())
