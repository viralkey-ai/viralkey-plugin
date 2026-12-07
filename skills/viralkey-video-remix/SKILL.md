---
version: 1.1.0
name: viralkey-video-remix
description: >
  Remake a reference video (upload or TikTok/IG/YouTube/Douyin/XHS link) or produce a multi-scene original spokesperson or short-drama video via Viralkey.
  Use when: "remix video", "recreate reference", "short drama", "复刻视频", "原创短剧".
  NOT for: hook+UI demos (viralkey-hook-demo), memes (viralkey-meme), or MVs (viralkey-music-mv).
argument-hint: "[reference-url-or-script] [--asset <video-or-character>]"
---

<!-- @generated AI-assisted -->
# Viralkey Video Remix & Original Video

Reference video recreation (`mode: video-remix`) and multi-scene original storytelling (`mode: original-video`) executed privately on Viralkey's cloud studio.

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Choose Route & Collect Inputs (Ask at Most 3 Short Questions)
1. **Route**:
   - Remaking/adapting a specific reference clip → `mode: video-remix`
   - Multi-scene original spokesperson, founder story, vlog, or short drama → `mode: original-video`
2. **Source Material**: Reference social URL or uploaded video (`video-remix`), or script/story premise (`original-video`).
3. **Cast & Specs**: Optional spokesperson/character photo (`--asset` / `asset_id`), aspect ratio, and language.

## Step 2 — Launch Cloud Black-Box Workflow
- **Remote MCP**: `start_workflow(mode="video-remix" | "original-video", brief="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode <video-remix|original-video> --brief "<brief>" [--asset <path-or-id>] --wait --json`.
- Present any `waiting_input` script/plan/cost confirmation to the user before calling `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- Never bypass to manual `generate_video` loops for multi-shot remixes or short dramas.
- Preserve `request_id` and `workflow_run_id` across timeouts or reconnects.
