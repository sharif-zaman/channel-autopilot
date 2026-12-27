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
- [x] C6. Package the update zip (leave config.yaml and state/published.json out) and write Windows apply steps
- [x] C7. Give the user the steps: delete old videos in Studio, reset state/published.json to {}, apply zip, run Voice test, run Build next batch, approve
- [x] C8. (Optional) Refresh the Claude Doc with the new workflow

## Notes for whoever resumes
- Repo is at /home/claude/channel-autopilot. Test with TTS_ENGINE=silent, or Kokoro with KOKORO_MODEL and KOKORO_VOICES pointing at the files in the scratchpad kokoro folder.
- User's repo state: videos 1-12 will be deleted from YouTube, so state/published.json must be reset to {} on his side.
- User's playlists exist on the channel; add-to-playlist finds them by title.
- User keeps everything AI voice and publishes manually (private uploads, he makes them public).
- Future ideas: paid plan later for more channels; Shorts caption styling; per-video animated diagrams for new topics.

## Status 2026-12-25
All chunks C1-C8 done. The user ran the update ("All went well"). Next work is new: next batch of scripts (videos 13+), based on retention data from the first videos.

## Next batch (videos 13+)
- [x] N1. Research done 2026-12-26 (sources: developereducators state-of-developer-youtube-2026 and coding-youtuber-statistics-2026, TechCrunch 2026-07-20 AI slop clarification, vidIQ Shorts algorithm). No data found on views for "free AI tools" lists.
  Findings: AI & Coding is the largest dev-YouTube category (799 of 3,488 channels); median views by length Q1 2026: 60+ min 903, 15-30 min 777, 1-5 min 632, 30-60 min 558, 5-15 min 489; weekly upload is most common, daily 10.4%; YouTube July 2026 rules flag repetitive/template content with little variation; Shorts: first 1-3 seconds, swipe-away metric, link a related video from a Short.
  Recommendation: vary formats across the batch (explainer with code, measured comparison, one or two researched tool videos), keep hooks, avoid a single template.
- [x] N2. Decided 2026-12-25: no free-tools videos; add standalone Shorts. Batch 2 = videos 013-024:
  Explainers (runnable Java): 013 attention from scratch; 014 context window as a token budget; 015 retries with backoff and jitter for LLM calls; 016 semantic cache for LLM answers; 017 streaming tokens (SSE) in Java; 018 token cost tracker with budget limit.
  Measured (we run it, synthetic data, labelled as such): 019 RAG chunk size (recall@3); 020 temperature vs top-p; 021 int8 vs int4 error; 022 brute-force vs LSH search (speed and recall); 023 greedy vs beam search on a toy model; 024 cosine vs dot vs Euclidean ranking.
  Playlists: 013,014,017,021,023 -> LLM Internals; 015,016,018 -> AI Agents and MCP (rename later if wanted); 019,020,022,024 -> new "Measured: LLM Experiments in Java".
- [x] S1. Standalone Shorts support done: videos/<id>/short.yaml (example in tools/examples/short.yaml.example), pipeline/short_solo.py, build.yml step, upload uses its title. Tested on 005 (18 s, 1080x1920).
- [x] N3. Group 1 done: 013-attention, 014-context-budget, 015-retry-backoff (Java ran, expect lines pass, silent test render OK: 2:17, 2:14, 1:57). Generator: tools/gen_batch2_g1.py (one-off; edit yaml directly now). Not yet in queue.yaml (add at N8).
- [x] N4. Group 2 done: 016-semantic-cache, 017-streaming-sse, 018-token-cost (Java ran, expect lines pass, silent test render OK: 2:19, 1:51, 1:58). Generator tools/gen_batch2_g2.py. Not yet in queue.yaml (add at N8).
- [x] N5. Group 3 done: 019-chunk-size, 020-temp-vs-top-p, 021-int8-vs-int4 (measured experiments, Java ran, expect lines pass, silent test render OK: 2:17, 2:25, 2:27). Generator tools/gen_batch2_g3.py. Not yet in queue.yaml (add at N8). Honest results: chunk-size toy found 2/4/3/7/6 of 12, non-monotonic.
- [x] N6. Group 4 done: 022-brute-vs-lsh, 023-greedy-vs-beam, 024-cosine-dot-euclid (Java ran, expect lines pass, silent test render OK: 2:23, 2:16, 2:34). Generator tools/gen_batch2_g4.py. All 12 batch-2 scripts exist (013-024); none in queue.yaml yet (add at N8). LSH counted comparisons not seconds.
- [x] N7. Standalone Shorts done for 013-024: videos/<id>/short.yaml (hook, real output line, takeaway), 14-22 s each, silent test render OK. Generator tools/gen_shorts_g2.py. Note: code/output text in Shorts is small on a phone (video is scaled to 1080 wide) - consider zoom later.
- [x] N8. channel-update-6.zip built and sent (148 files; no config.yaml, state, out, secrets). Queue has 001-024; next batch = 013-024 (verified with state of 001-012 published). Windows steps given. Remaining: user applies zip, runs Build next batch, approves, publishes in Studio.

## Batch 3 (videos 025-036) - planned 2026-12-26, awaiting user OK of the list
Needs fact research with sources for every history video (dates/names), listed in descriptions. Each video: runnable Java, expect lines, standalone short.yaml.
How We Got Here (new playlist "How We Got Here"): 025 ELIZA (1966) in Java; 026 the perceptron (1958): learns AND/OR, fails XOR; 027 XOR solved: backpropagation in a tiny net; 028 n-gram language model (autocomplete); 029 TF-IDF keyword search -> embeddings; 030 word vectors: one-hot to embeddings; 031 RNNs forget, attention fixes it (simulated memory decay); 032 Java: from classes to records and pattern matching (verify versions).
Practical: 033 mock LLM server for tests; 034 prompt templates in Java; 035 chat memory with summaries; 036 timeouts and circuit breakers for AI calls.
- [x] B3-0. User approved the list 2026-12-26 (continue)
- [x] B3-1. Done: 025-eliza, 026-perceptron, 027-backprop-xor. Facts researched and cited in descriptions (UMBC ELIZA paper page, Cornell Chronicle perceptron page, Wikipedia XOR/ANN history pages, ADS record of the 1986 Nature paper). Java ran, expect lines pass, silent test render OK (2:45, 2:20, 2:39). Generator tools/gen_batch3_g1.py. Backprop net converged from all 12 seeds tried.
- [x] B3-2. Done: 028-ngram-model, 029-tfidf-search, 030-word-vectors. Facts cited in descriptions: IEEE Spectrum (Markov 1913, Shannon 1948), Robertson IDF page (Spärck Jones 1972), arXiv 1301.3781 (word2vec, Jan 2013). Java ran, expect lines pass, silent test render OK (2:53, 2:47, 2:33). Generator tools/gen_batch3_g2.py. Honest notes: 030 is a counting toy, not word2vec; car/dog 0.80 shown as a weakness.
- [x] B3-3. Done: 031-rnn-vs-attention, 032-java-records-patterns, 033-mock-llm-server
- [x] B3-4. Done: 034-prompt-templates, 035-chat-memory-summary, 036-timeouts-circuit-breaker. Java ran, expect lines pass, silent test render OK (2:24, 2:07, 2:41). Generator tools/gen_batch3_g4.py. Honest notes: 035 summarizer is a stand-in that loses the name; 036 is a teaching version, not thread-safe.
- [x] B3-5. Done: short.yaml for 025-036 (tools/gen_shorts_g3.py), all rendered 1080x1920, 14-22 s. New optional `only:` on output scenes (035 uses it). Output text is small on phones for long outputs.
- [x] B3-6. Done: queue.yaml lists 001-036; channel-update-7.zip built (72 files, no config/state/out/secrets). User applies zip, then Build next batch (next = 025-036 once 013-024 published).

## Batch 4 (037-048) - "Build a mini LLM stack in Java" (must be uploaded by ~Dec 30 so it can start Jan 1)
Stats check 2026-12-27: 28-day views were 0-3 per video, so no conclusions about topics yet. Plan keeps the proven template; each video is a small, measured, runnable piece. No video re-explains earlier ones (link to them by number).
Planned list (approve or change):
037 matrix-multiply (loop order measured) | 038 gradient-descent (learning rate too big diverges) | 039 cross-entropy (confident and wrong costs most)
040 training-loop (tiny character model learns from text) | 041 embedding-layer (lookup = one-hot times matrix) | 042 positional-encoding (sin/cos, why order needs it)
043 transformer-block (toy, shapes and residual) | 044 kv-cache (multiplications counted with and without) | 045 sampling-loop (generate with the trained model)
046 perplexity (from loss) | 047 save-load-weights (round trip check) | 048 putting-it-together (train, save, load, generate)
Playlist: new "Mini LLM in Java" for all 12. Experiment this batch: titles in half the videos phrased as a question.
- [x] B4-0. Plan written 2026-12-27
- [x] B4-1. Done: 037-matrix-multiply, 038-gradient-descent, 039-cross-entropy. Java ran, expect lines pass, silent test render OK (2:00, 2:04, 2:10). Generator tools/gen_batch4_g1.py. 037 timings vary by machine (narration is qualitative; only "same result: true" is checked). Titles: 037 and 039 are questions (title experiment).
- [x] B4-2. Done: 040-training-loop, 041-embedding-layer, 042-positional-encoding. Java ran, expect lines pass, silent test render OK (2:06, 1:44, 1:56). Generator tools/gen_batch4_g2.py. Notes: 040 memorizes one sentence, still improving at 400 steps; 042 cites Vaswani 2017 sec 3.5, sinusoidal only. Question-titles so far: 037, 039, 041.
- [x] B4-3. Done: 043-transformer-block, 044-kv-cache, 045-sampling-loop. Java ran, expect lines pass, silent test render OK (1:59, 1:36, 1:51). Generator tools/gen_batch4_g3.py. Notes: 043 one head, untrained, causal-mask test passes; 044 counts projections (4224 vs 192), not time, cache costs memory; 045 gibberish by design (one-char model), temp rescales counts. Question-titles so far: 037, 039, 041, 043.
- [x] B4-4. Done: 046-perplexity, 047-save-load-weights, 048-mini-llm-end-to-end. Java ran, expect lines pass, silent test render OK (2:00, 1:45, 1:57). Generator tools/gen_batch4_g4.py. Notes: 046 first held-out text accidentally had identical bigrams to train (same perplexity) -> replaced; add-one smoothing, only comparable within same text+tokenizer; 047 simple teaching format; 048 gibberish by design, ends series. Question-titles: 037, 039, 041, 043, 046.
- [x] B4-5. Done: short.yaml for 037-048 (tools/gen_shorts_g4.py), all rendered 1080x1920, 13-23 s; `only:` used to trim long outputs. Output text small on phones for long lines (038, 042).
- [ ] B4-6. Queue, test render, zip (channel-update-8.zip), Windows steps

## Where things live
queue.yaml = order of all videos (a batch = next 12 unpublished, videos_per_batch in config.yaml); videos/<id>/video.yaml = one video's details; state/published.json = what is uploaded; PROGRESS.md = plans and progress.
