"""Shared helpers for every pipeline stage."""
import json
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def config():
    return yaml.safe_load((ROOT / "config.yaml").read_text())


def split_id(video_id):
    """'013-x' -> ('013-x', 'video'); '013-x~short' -> ('013-x', 'short') for a standalone Short script."""
    base, _, name = video_id.partition("~")
    return base, (name or "video")


def spec(video_id):
    base, name = split_id(video_id)
    data = yaml.safe_load((ROOT / "videos" / base / f"{name}.yaml").read_text())
    if name != "video":  # a standalone Short inherits the code settings of its video unless it sets its own
        parent = yaml.safe_load((ROOT / "videos" / base / "video.yaml").read_text())
        for key in ("main_class", "expect", "category_id", "tags"):
            data.setdefault(key, parent.get(key))
    return data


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
