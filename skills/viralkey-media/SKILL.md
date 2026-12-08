---
version: 1.2.0
name: viralkey-media
description: >
  Generate or edit images and videos directly with Viralkey's live model catalog via Remote MCP or Viralkey CLI.
  Use when: "generate an image", "make a video", "animate photo", "list Viralkey models", "estimate credits".
  NOT for: MVs (viralkey-music-mv), ads (viralkey-marketing), memes (viralkey-meme), hook+demo, product shoots, covers, or remixes.
argument-hint: "[prompt] [--model <name>] [--image|--video <path-or-asset-id>]"
---

<!-- @generated AI-assisted -->
# Viralkey Media

Direct image and video generation using the user's connected Viralkey account, live model schemas, and credit wallet.

## Step 0 — Auth & Transport
- **Remote MCP (`https://mcp.viralkey.ai/mcp`)**: Use connected tools after a single browser OAuth (`viralkey:mcp`). Never copy browser cookies, read stored tokens, or treat this skill as authorization to spend credits.
- **Viralkey CLI (`viralkey` / `vk`, optional for local files & shell pipelines)**: If `viralkey` is installed, verify `viralkey account status` (ask user to run `viralkey auth login` if expired).

## Step 1 — Discover Live Schema (Never Hardcode Models or Prices)
1. Call `list_models` (or `viralkey model list --json`), then `get_model_schema` (or `viralkey model get <model> --json`) for the chosen model.
2. Honor the user's selected model and output intent. Read actual modes, resolution casing, duration limits, and reference constraints from the live schema.
3. For local reference media:
   - CLI: pass `--image ./file.png` directly (auto-uploads) or run `viralkey upload create <path>`.
   - Remote MCP: use `create_upload_url` → HTTP PUT (never send OAuth Bearer to storage) → `finalize_upload`, or ask the user to upload on `viralkey.ai` and pass the returned `asset_id`. Never treat a local path or arbitrary URL as an `asset_id`.

## Step 2 — Estimate, Submit & Poll
1. Call `get_account` when needed, then `estimate_generation` (or `viralkey generate cost`) with complete inputs. Report the chosen model and credit estimate.
2. Submit with the returned `revision` and one UUID `request_id`:
   - MCP: `generate_image` or `generate_video` → poll `get_generation` respecting `poll_after_seconds` → `get_asset`.
   - CLI: `viralkey generate create <model> --mode <mode> --prompt "..." [--image <path-or-id>] --wait --json`.
3. If the server rejects a stale `revision`, re-estimate and report the new cost before submitting.

## Step 3 — Delivery & Recovery Rules
- Match the user's language; keep technical flags English. Show real delivery URLs cleanly without raw JSON dumps.
- On timeout, disconnect, or `submission_unknown`, query `get_generation` / `list_generations` or replay the **exact same `request_id` and inputs**. Never invent a new UUID to retry an unknown submission.
- Never attach the MCP OAuth Bearer token to media delivery URLs (`assets.viralkey.ai` / `cdn.viralkey.ai`). Never purchase credits or alter subscriptions.
