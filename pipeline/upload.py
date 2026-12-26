"""Upload an approved video and its thumbnail, then record it as published.

Environment:
  PRIVACY     public (default), unlisted or private
  PUBLISH_AT  optional ISO time, for example 2027-01-05T15:00:00Z. Uploads as private and goes public then.
  DRY_RUN=1   print what would be uploaded and stop.
"""
import datetime
import os
import sys
import time

import yaml

from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

from common import ROOT, outdir, save_state, spec, state

vid = sys.argv[1]
s = spec(vid)
out = outdir(vid)

description = s["description"].strip()
chapters = out / "chapters.txt"
if chapters.exists():
    description += "\n\nChapters:\n" + chapters.read_text().strip()

privacy = os.environ.get("PRIVACY", "public")
status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}
if os.environ.get("PUBLISH_AT"):
    status.update(privacyStatus="private", publishAt=os.environ["PUBLISH_AT"])

body = {
    "snippet": {
        "title": s["title"],
        "description": description,
        "tags": s.get("tags", []),
        "categoryId": str(s.get("category_id", "28")),
    },
    "status": status,
}

if os.environ.get("DRY_RUN") == "1":
    print("Would upload", out / "video.mp4", "with", body)
    sys.exit(0)

from yt import youtube  # imported late so a dry run needs no secrets

yt = youtube()
request = yt.videos().insert(
    part="snippet,status", body=body,
    media_body=MediaFileUpload(str(out / "video.mp4"), chunksize=8 * 1024 * 1024, resumable=True),
)
response, attempts = None, 0
while response is None:
    try:
        _, response = request.next_chunk()
    except HttpError as e:
        attempts += 1
        if e.resp.status < 500 or attempts > 5:
            raise
        time.sleep(2 ** attempts)

video_id = response["id"]
try:
    yt.thumbnails().set(
        videoId=video_id, media_body=MediaFileUpload(str(out / "thumbnail.png"))).execute()
except HttpError as e:
    print(f"::warning::Thumbnail was not set ({e.resp.status}). Custom thumbnails need a verified channel.")

playlist_name = s.get("playlist")
playlist_ok = None
if playlist_name:
    from yt import add_to_playlist
    try:
        add_to_playlist(yt, playlist_name, video_id)
        playlist_ok = True
        print(f"Added to playlist: {playlist_name}")
    except HttpError as e:
        playlist_ok = False
        print(f"::warning::Could not add to playlist '{playlist_name}' ({e.resp.status}). "
              "The token probably lacks the youtube scope. Regenerate YT_REFRESH_TOKEN, or add it by hand in Studio.")

short_id = None
short = out / "short.mp4"
if short.exists():
    solo = ROOT / "videos" / vid / "short.yaml"
    short_title = yaml.safe_load(solo.read_text())["title"] if solo.exists() else s["title"]
    short_body = {
        "snippet": {
            "title": (short_title if len(short_title) <= 88 else short_title[:85] + "...") + " #Shorts",
            "description": f"Full video: https://www.youtube.com/watch?v={video_id}\n\n#Shorts #Java #AI",
            "tags": s.get("tags", []) + ["Shorts"],
            "categoryId": str(s.get("category_id", "28")),
        },
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False},
    }
    req = yt.videos().insert(part="snippet,status", body=short_body,
                             media_body=MediaFileUpload(str(short), chunksize=8 * 1024 * 1024, resumable=True))
    resp, tries = None, 0
    while resp is None:
        try:
            _, resp = req.next_chunk()
        except HttpError as e:
            tries += 1
            if e.resp.status < 500 or tries > 5:
                print(f"::warning::The Short was not uploaded ({e.resp.status}).")
                break
            time.sleep(2 ** tries)
    if resp:
        short_id = resp["id"]
        print(f"Uploaded Short https://www.youtube.com/shorts/{short_id} (private)")

done = state()
done[vid] = {
    "youtube_id": video_id,
    "uploaded_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "privacy": status["privacyStatus"],
}
if short_id:
    done[vid]["short_youtube_id"] = short_id
if playlist_ok is not None:
    done[vid]["playlist"] = playlist_name
    done[vid]["playlist_added"] = playlist_ok
if "publishAt" in status:
    done[vid]["publish_at"] = status["publishAt"]
save_state(done)
print(f"Uploaded https://www.youtube.com/watch?v={video_id}")
