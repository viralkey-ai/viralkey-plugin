---
version: 1.2.0
name: viralkey-music-mv
description: >
  Plan and produce a full music video (MV) for an existing song or a newly generated track via Viralkey's cloud Music MV studio.
  Use when: "make a music video", "turn my song into an MV", "music video", "配个 MV", "音乐视频".
  NOT for: single silent clips (viralkey-media), reference video remixes (viralkey-video-remix), or commercial ads (viralkey-marketing).
argument-hint: "[song-or-brief] [--asset <audio-or-image>]"
---

<!-- @generated AI-assisted -->
# Viralkey Music MV

End-to-end music video production executed privately on Viralkey's cloud studio (`mode: music`). Viralkey backend handles music/lyrics analysis, visual planning, shot generation, and final assembly.

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`). Ask the user to sign in if unauthenticated.

## Step 1 — Collect Inputs (Ask at Most 3 Short Questions)
Skip details already provided in context:
1. **Song source**: Existing audio (`--asset ./song.mp3` or uploaded `asset_id`), lyrics, or generate a new song (genre, mood, language, vocal style).
2. **Visual direction**: Performance MV, narrative story, anime/stylized, or lyric visual, plus aspect ratio (`16:9` or `9:16`).
3. **Optional visual reference**: Character or style reference image asset.

## Step 2 — Launch Cloud Black-Box Workflow
- **Remote MCP**: Call `start_workflow(mode="music", brief="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow` respecting `poll_after_seconds`.
- **CLI**: `viralkey studio run --mode music --brief "<brief>" [--asset <path-or-id>] --wait --json`.

## Step 3 — Handle Checkpoints (`waiting_input`)
- When `status == "waiting_input"`, present `waiting_question` and any credit estimate cleanly to the user.
- After confirmation, resume the same workflow via `reply_workflow` or `viralkey studio reply --conversation <id> --tool-id <id> --answers-json '{...}' --wait`.

## Step 4 — Hard Rules
- **Never bypass the studio workflow**: Do not manually author shot-by-shot MV prompts or piece together clips via raw `generate_video` — Viralkey backend owns beat sync, scene planning, and final assembly.
- Preserve the same `request_id` and `workflow_run_id` across timeouts or reconnects.
- Deliver finished URLs and a concise summary in the user's language; never dump raw JSON.
