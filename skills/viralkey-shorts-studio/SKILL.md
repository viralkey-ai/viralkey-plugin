---
version: 1.2.0
name: viralkey-shorts-studio
description: >
  Produce 9:16 presenter short videos (Reels, TikTok, Shorts) using Viralkey cloud analysis & server-compiled media plus local HTML/Chromium/FFmpeg rendering.
  Use when: "Shorts Studio", "/shorts", "talking-head reel", "swap presenter into reference video".
  NOT for: memes (viralkey-meme), raw UI splices (viralkey-hook-demo), music MVs, or single images.
argument-hint: "[topic or reference clip] [--influencer <name>] [--own-recording <path>]"
---

<!-- @generated AI-assisted -->
# Viralkey Shorts Studio (Hybrid Cloud Media + Local HTML Render)

Combine **Viralkey Cloud** (black-box reference video analysis, owned AI influencers, server-compiled still/take generation, speech, and commercial-safe BGM) with your **local LLM + Chromium/Playwright + FFmpeg** for instant, pixel-accurate motion design and unlimited local CSS/HTML polish loops.

## Step 0 — Pick Execution Lane
1. **Hybrid Local Render (Recommended when local shell + Chrome/Playwright + FFmpeg are available)**:
   - Run all analysis and AI media generation through Viralkey Remote MCP (`https://mcp.viralkey.ai/mcp`) so identity consistency, room geometry, dry close-miked speech, and prompt craft stay server-compiled.
   - Run word alignment, HTML/CSS/JS kinetic motion graphics, visual screenshot QA, and `-14 LUFS` FFmpeg audio mastering locally (`references/local-render.md`).
2. **Headless Cloud Fallback (No local browser/FFmpeg)**:
   - Upload local assets via `create_upload_url` → HTTP PUT (no OAuth Bearer) → `finalize_upload`, then call `start_workflow(mode="shorts-studio", brief=..., brand_id=..., asset_ids=..., request_id=<uuid>)` and poll `get_workflow` / `reply_workflow`.

## Step 1 — Resolve Character, Assets & Reference Breakdown (Cloud)
1. **Owned AI character**: Call `list_influencers` to find an owned presenter (`influencer_id`, portrait/sheet `reference_url`, configured `voice_url`).
2. **Upload local files**: For any local reference clip, user photo, real product screenshot/recording, or voice sample, call `create_upload_url` → HTTP `PUT` raw bytes (never send OAuth Bearer to storage) → `finalize_upload` to get an `asset_id`.
3. **Reference video teardown**: Call `analyze_video(asset_id=..., language=..., request_id=<uuid>)` (poll `get_video_analysis` if `status == "running"`). Use the returned measured shot cuts, keyframes, transcript, chapters, and style observations to plan beat rhythm, layout devices, and shot list.
4. **Own-recording mode**: If the user supplies their own talking-head recording to cut and edit directly, skip AI host/room/take generation and slice their local footage directly in FFmpeg.

## Step 2 — Generate Stills, Takes, Voice & BGM (Cloud Black-Box)
Never hand-write raw multi-shot video/image prompts or bypass Viralkey's server-compiled tools. Pass only high-level structured slots with one stable UUID `request_id` per call and poll `get_generation`:
1. **Stills & Location (`generate_shorts_asset`)**:
   - `studio_room` (16:9 rectilinear empty filming set), `casting_sheet` (2-panel host sheet when no influencer/photo), `identity_sheet` / `wardrobe_sheet`, `story_object` (1:1 recurring prop/product), or `editorial_still` (clean zero-text imagery).
2. **Voice & BGM**:
   - Dry voice sample or audio-first performance beats: `generate_speech` (pass `influencer_id` or `voice_asset_id` for voice cloning, or built-in `seed-tts-2.0`).
   - Commercial-safe BGM: call `list_audio_presets` first (zero credits, returns BPM & `drop_sec`), or `generate_music` for custom instrumental tracks.
3. **Presenter Takes & B-Roll (`generate_shorts_take`)**:
   - `talking_head`: pass `influencer_id` (auto-binds portrait/sheet and voice) or `presenter_asset_id`, plus `room_asset_id`, optional `story_object_asset_id` / `voice_asset_id`, `shot_size`, `posture_and_action`, `dialogue`, `language`, `delivery_energy` (`1-5`), `body_beats`, and exact `seconds` (`4-15`).
   - `silent_presenter_broll` or `broll`: pass `broll_shots[]` or `posture_and_action` (`720p` default, silent).
   - **Budget discipline**: Generate each take once at target resolution (`1080p` default, `720p` when budget-capped). Replace a single take at most once only for hard defects (wrong likeness, missing words, malformed hands); never waste paid retries on subjective taste.
   - **Never fabricate fake UI**: Real apps and dashboards must come from real user screenshots/recordings or clean local HTML/CSS diagrams.

## Step 3 — Local Alignment, HTML/Chrome Visual QA & Final Master
Download finished Viralkey asset URLs locally (**never attach the MCP OAuth Bearer token to CDN/storage hosts**), then follow `references/local-render.md` end to end:
1. Extract and normalize continuous voice track (`-14 LUFS`) and compute word-level timestamps locally.
2. Author a deterministic `window.seek(t)` HTML/CSS/JS composition (`1080x1920`, `24` or `30fps`) with real editorial layout variety (split-screen, letterbox step selector, white spotlight cards, dark-bezel proof window + presenter PiP, smash-cut outro) and word-highlighted captions respecting `9:16` safe margins.
3. **Mandatory Local Visual QA**: Render `8-12` keyframe screenshots via local Chromium/Playwright, inspect every beat for text clipping, face/caption collisions, contrast, and aspect ratios, and polish CSS/HTML locally until spotless before encoding.
4. Capture frames + mix `-14 LUFS` voice, sidechain-ducked BGM (`0.14-0.22`), and sparse beat-snapped SFX in FFmpeg; verify zero black frames and integrated loudness before delivering the final MP4 with title, caption, and hashtags.

## Recovery & Billing Guardrails
- On timeout, disconnect, or `submission_unknown`, query `get_generation` / `get_video_analysis` or replay the **exact same `request_id` and inputs**. Never mint a new UUID to retry an unknown paid submission.
- Never purchase credits, alter subscriptions, or attach OAuth tokens to media delivery URLs.
