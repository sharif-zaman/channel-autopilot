# Progress tracker (Tech and AI channel, 12-video relaunch)

Rule: one small chunk per session turn. After each chunk, tick it here and in the task list. Stop when limits get close.
Last updated: 2026-12-25

## Done
- [x] Voice switched to Kokoro (Apache-2.0), default voice am_michael, tested here; voice-test workflow lists 6 male voices
- [x] New renderer: hook scene, animated code reveal, typed output, bars and flow diagrams, burned-in captions, music and sound effects (pipeline/render.py, audio.py)
- [x] Shorts: vertical clip per video (pipeline/short.py), uploaded private with the video (upload.py)
- [x] New thumbnails with highlighted words and a terminal card of real output
- [x] Playlists handled during upload (retry on 409), fix-playlists workflow
- [x] Manual publishing mode (uploads private), batch of 12
- [x] All 12 scripts rewritten: hook first, diagrams, conversational narration (tools/gen_scripts.py wrote them; edit video.yaml directly from now on)
- [x] Code files reformatted so on-screen code is readable; code line ranges updated

## Feedback from user
- Voice am_michael is acceptable; pace right; visuals engaging. Listening to 8 voice samples (Voice-samples.mp3). Voice chosen: Voice 3 = am_eric (now the default in narrate.py and build.yml).
- Sample voice order: 1 am_michael, 2 am_adam, 3 am_eric, 4 am_liam, 5 am_onyx, 6 am_fenrir, 7 bm_george (British), 8 bm_lewis (British)

## Pending (do in this order, each is independent)
- [x] C1. Split 002 code scene lines 36-53 into two scenes (font is only 25px). Edit videos/002-mcp-server/video.yaml and tools/gen_scripts.py
- [x] C2. Run run_code.py on all 12 and confirm every `expect:` check passes after the code edits
- [x] C3. Silent test render of all 12 (render, thumbnail, short); fix any error; look at one contact sheet
- [x] C4. Real Kokoro test of ONE video (005): check duration, loudness, captions in sync, short.mp4
- [x] C5. Update README (Kokoro, Shorts, manual mode, voice choice) and re-parse all workflow and Python files
- [ ] C6. Package the update zip (leave config.yaml and state/published.json out) and write Windows apply steps
- [ ] C7. Give the user the steps: delete old videos in Studio, reset state/published.json to {}, apply zip, run Voice test, run Build next batch, approve
- [ ] C8. (Optional) Refresh the Claude Doc with the new workflow

## Notes for whoever resumes
- Repo is at /home/claude/channel-autopilot. Test with TTS_ENGINE=silent, or Kokoro with KOKORO_MODEL and KOKORO_VOICES pointing at the files in the scratchpad kokoro folder.
- User's repo state: videos 1-12 will be deleted from YouTube, so state/published.json must be reset to {} on his side.
- User's playlists exist on the channel; add-to-playlist finds them by title.
- User keeps everything AI voice and publishes manually (private uploads, he makes them public).
- Future ideas: paid plan later for more channels; Shorts caption styling; per-video animated diagrams for new topics.
