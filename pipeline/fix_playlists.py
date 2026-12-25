"""Add already-uploaded videos to their playlists. Safe to run more than once.

Needs a YT_REFRESH_TOKEN made with the youtube scope (run get_refresh_token.py).
"""
import sys

from googleapiclient.errors import HttpError

from common import save_state, spec, state
from yt import add_to_playlist, youtube

done = state()
yt = youtube()
failed = 0
for vid, entry in done.items():
    if entry.get("playlist_added") is True or not entry.get("youtube_id"):
        continue
    try:
        name = spec(vid).get("playlist")
    except FileNotFoundError:
        continue
    if not name:
        continue
    try:
        add_to_playlist(yt, name, entry["youtube_id"])
        entry["playlist"], entry["playlist_added"] = name, True
        print(f"{vid}: added to '{name}'")
    except HttpError as e:
        failed += 1
        print(f"::error::{vid}: could not add to '{name}' ({e.resp.status}). Check that the token has the youtube scope.")
    save_state(done)
sys.exit(1 if failed else 0)
