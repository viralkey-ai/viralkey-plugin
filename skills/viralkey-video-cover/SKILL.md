---
version: 1.2.0
name: viralkey-video-cover
description: >
  Create truthful, click-worthy covers and thumbnails for TikTok, Reels, Shorts, and YouTube matching the target video via Viralkey.
  Use when: "make a thumbnail", "YouTube thumbnail", "video cover", "Shorts cover", "做视频封面".
  NOT for: generating the video itself (viralkey-media / viralkey-marketing) or physical catalog photoshoots (viralkey-product-shoot).
argument-hint: "[video-topic-or-headline] [--asset <video-or-frame>]"
---

<!-- @generated AI-assisted -->
# Viralkey Video Cover

High-impact video cover and thumbnail generation executed privately on Viralkey's cloud studio (`mode: video-cover`).

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Collect Inputs (Ask at Most 3 Short Questions)
1. **Video / Reference Asset**: Uploaded video, frame, or face/product reference (`--asset` or `asset_id`).
2. **Platform & Aspect Ratio**: `16:9` (YouTube) or `9:16` / `3:4` (TikTok / Reels / Shorts).
3. **Truthful Topic & Optional Headline**: Core truthful topic and optional short text hook.

## Step 2 — Launch Cloud Black-Box Cover Workflow
- **Remote MCP**: `start_workflow(mode="video-cover", brief="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode video-cover --brief "<brief>" [--asset <path-or-id>] --wait --json`.
- Handle any `waiting_input` checkpoint via `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- **Never bypass to raw `generate_image`** with hand-written thumbnail prompts — Viralkey backend owns cover framing and typography guidance.
- Preserve `request_id` and `workflow_run_id` across retries.
