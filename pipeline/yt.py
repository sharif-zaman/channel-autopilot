"""YouTube API clients built from the three repository secrets."""
import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


def credentials():
    return Credentials(
        None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
    )


def youtube():
    return build("youtube", "v3", credentials=credentials(), cache_discovery=False)


def analytics():
    return build("youtubeAnalytics", "v2", credentials=credentials(), cache_discovery=False)


def playlist_id(yt, title):
    """Find the channel's playlist with this exact title, or create it (public, so viewers can find it)."""
    token = None
    while True:
        resp = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=token).execute()
        for item in resp.get("items", []):
            if item["snippet"]["title"] == title:
                return item["id"]
        token = resp.get("nextPageToken")
        if not token:
            break
    created = yt.playlists().insert(
        part="snippet,status",
        body={"snippet": {"title": title}, "status": {"privacyStatus": "public"}},
    ).execute()
    return created["id"]


def add_to_playlist(yt, title, video_id):
    pid = playlist_id(yt, title)
    yt.playlistItems().insert(
        part="snippet",
        body={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}},
    ).execute()
    return pid
