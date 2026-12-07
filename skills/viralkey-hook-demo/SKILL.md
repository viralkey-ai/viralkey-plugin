---
version: 1.1.0
name: viralkey-hook-demo
description: >
  Compose vertical 9:16 hook-plus-demo software and product videos pairing an attention hook with real owned UI recordings or screenshots via Viralkey.
  Use when: "hook demo video", "SaaS UI demo", "magic moment clip", "old vs new demo", "钩子演示短视频".
  NOT for: brand memes (viralkey-meme), founder commentary clips (viralkey-social-growth), or reference video remixes (viralkey-video-remix).
argument-hint: "[selling-point] [--asset <ui-recording-or-screenshot>]"
---

<!-- @generated AI-assisted -->
# Viralkey Hook + Demo

Vertical 9:16 hook-and-demo video production executed privately on Viralkey's cloud studio (`mode: hook-demo`).

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Collect Required Inputs (Ask at Most 3 Short Questions)
1. **Real Product UI Asset (Required)**: Ask for a real owned screen recording or UI screenshots (`--asset ./demo.mp4` or uploaded `asset_id`). **Never fabricate fake product UI.**
2. **Core Selling Point**: The specific pain point and "magic moment" shown in the UI.
3. **Brand & Language**: Optional `brand_id`, target language, and voice/audience tone.

## Step 2 — Launch Cloud Black-Box Workflow
- **Remote MCP**: `start_workflow(mode="hook-demo", brief="...", brand_id="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode hook-demo --brief "<brief>" --asset <path-or-id> [--brand <brand_id>] --wait --json`.
- Forward any `waiting_input` checkpoint to the user and resume via `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- Never invent fake software screens or bypass `start_workflow` with manual `generate_video` calls.
- Preserve `request_id` and `workflow_run_id` across timeouts or reconnects.
