# Channel autopilot

A weekly pipeline for a Java and AI explainer channel. GitHub Actions runs your Java code, narrates the script,
renders the video and thumbnail, then waits for you to reply `approve` on a GitHub issue before it uploads.
Cost: $0 on a public repository.

## What runs when

| When | Workflow | What happens |
| --- | --- | --- |
| Mondays 14:00 UTC | Build next video | Picks the next video in `queue.yaml`, runs the code, narrates, renders, opens an issue |
| When you comment `approve` on the issue | Approve and publish | Uploads the video and thumbnail, records it in `state/published.json`, closes the issue |
| Sundays 15:00 UTC | Weekly stats | Writes `stats/weekly.csv` and `stats/summary.md` |

You can also start any workflow by hand from the Actions tab.

## One-time setup (about 45 minutes, needs your accounts)

1. Create a **public** GitHub repository and push this folder to it.
2. Edit `config.yaml` and set `channel_name`.
3. In Google Cloud Console, create a project, then enable **YouTube Data API v3** and **YouTube Analytics API**.
4. Create an OAuth client of type **Desktop app**, and download `client_secret.json`. On the consent screen, add yourself as a test user.
   Then set the app's publishing status to **In production**. Apps left in testing can issue refresh tokens that expire after about a week, which would stop uploads silently.
5. On your own computer run:
   ```
   pip install google-auth-oauthlib
   python pipeline/get_refresh_token.py client_secret.json
   ```
   Sign in with the Google account that owns the channel. It prints `YT_REFRESH_TOKEN`.
6. In the repository go to Settings, Secrets and variables, Actions, and add three secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
7. Add a repository **variable** named `PRIVACY` with the value `private` for the first run, so the first upload is hidden. Delete it afterwards and uploads become public.
8. In YouTube Studio, verify the channel by phone so custom thumbnails are allowed, and check the default answer to the altered or synthetic content question under upload defaults.
9. Run **Build next video** from the Actions tab. When the issue appears, download the artifact, watch the video, and reply `approve`.

## Every month (about 30 minutes)

Add the next four videos. Each is a folder `videos/NNN-short-name/` holding a `video.yaml` and a `code/` folder with the Java files. Copy `001-token-sampling` as the model. Then add the ids to `queue.yaml`.
The pipeline warns you in the run log when one video is left and fails with an email when the queue is empty.

Keep each video's structure different where the topic calls for it, and keep at least one failure, benchmark or opinion of your own in every script. That is what keeps the channel monetizable.

## Rules built into the pipeline

- `expect:` in `video.yaml` lists lines the real program output must contain. If the code changes and the narration's numbers become wrong, the build fails instead of publishing.
- Only the repository owner's comments can trigger a publish.
- Videos are not published without your `approve` comment.

## What has and has not been tested

Tested end to end with a silent placeholder voice: queue pick, Java compile and run, output checks, scene frames, video and thumbnail rendering, chapters, and the upload step in dry-run mode. Piper's command line was checked against its help text.

Not tested yet, so expect to fix small things on the first run: the real Piper voice download and narration, the GitHub workflow files on GitHub, the YouTube upload and thumbnail calls, the stats query, and viewing the downloaded video on a phone. If phone viewing is awkward, set `PRIVACY=private`, upload from the pipeline, and publish with one tap in YouTube Studio.

## Licences to check

The default voice is `en_US-john-medium`, which Piper's own commercial-use list shows as public domain. Do not use lessac, ryan or hfc_male on a monetized channel. Run the **Voice test** workflow to hear john and norman, and change the voice by editing `PIPER_VOICE_URL` in `.github/workflows/build.yml`. This is not legal advice. Check the licence of any music before adding it. This scaffold uses none.

GitHub pauses scheduled workflows on a repository with no activity for 60 days. The weekly stats commits count as activity.

## Local test without a voice

```
pip install -r requirements.txt
export TTS_ENGINE=silent
python pipeline/run_code.py 001-token-sampling
python pipeline/narrate.py 001-token-sampling
python pipeline/render.py 001-token-sampling
python pipeline/thumbnail.py 001-token-sampling
```
You need Java 21, ffmpeg and the DejaVu fonts. The video appears in `out/001-token-sampling/`.

## Batch flow (every other day)

- **Build next batch** runs on the 1st and 15th, builds up to `videos_per_batch` videos, and opens one issue.
- Reply `approve` once. Each video is uploaded as private with a publish time, one every `days_between` days at `publish_hour_utc`.
- Slots continue from the latest scheduled video, so late approval never schedules into the past.
- If an `Approve:` issue is still open, the next scheduled build skips itself.
- Set the repository variable `PRIVACY` to `private` to upload without scheduling (for a test run).

## Manual publishing and playlists

- `publish_mode: manual` (the default) uploads every video as private. Make each one public in YouTube Studio when you want.
- Set `publish_mode: auto` to schedule videos instead, one every `days_between` days.
- Each video's `playlist:` name is found on your channel, or created, and the video is added during upload. The token needs the `youtube` scope (run `get_refresh_token.py` again if upload warns about playlists).
