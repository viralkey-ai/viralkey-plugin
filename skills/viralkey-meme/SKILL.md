---
version: 1.2.0
name: viralkey-meme
description: >
  Create brand meme posts, green-screen meme vertical videos, logo-tracked memes, and copyright-safe static meme cards via Viralkey.
  Use when: "make a meme video", "brand meme", "green-screen meme", "pain point meme", "梗图短视频", "绿幕贴片".
  NOT for: hook+UI product demos (viralkey-hook-demo), multi-shot commercials (viralkey-marketing), or raw text-to-video (viralkey-media).
argument-hint: "[brand-or-pain-point] [--brand <brand-id>] [--asset <path-or-id>]"
---

<!-- @generated AI-assisted -->
# Viralkey Meme

Brand-native meme video and static card creation executed privately on Viralkey's cloud meme studio (`mode: meme-post`). Viralkey backend owns template matching, single-emotion copy, green-screen compositing, and 9:16 rendering.

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Collect Inputs (Ask at Most 3 Short Questions)
1. **Brand / Product**: Existing `brand_id` (`list_brands`), website URL (`analyze_brand`), or a 1–2 sentence product summary.
2. **Core Angle**: Specific audience pain point, workflow frustration, or selling point to highlight.
3. **Format & Language**: Vertical 9:16 video (default) or static meme card, target language, and optional logo/product asset.

## Step 2 — Launch Cloud Black-Box Meme Workflow
- **Remote MCP**: Call `start_workflow(mode="meme-post", brief="...", brand_id="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode meme-post --brief "<brief>" [--brand <brand_id>] [--asset <path-or-id>] --wait --json`.
- If `status == "waiting_input"`, forward `waiting_question` to the user and resume via `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- **Never bypass to raw `generate_video` / `generate_image`** or invent green-screen meme prompts locally — Viralkey backend owns meme selection, captioning, and rendering.
- Preserve `request_id` and `workflow_run_id` across disconnects or timeouts.
- Deliver the finished media URL along with any social title, caption, and hashtags returned by the server.
