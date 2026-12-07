---
version: 1.1.0
name: viralkey-social-growth
description: >
  Create 4-6 slide vertical story carousels (product-slideshow) or 9:16 founder commentary clips (founder-react) via Viralkey.
  Use when: "TikTok slideshow", "story carousel", "founder react", "changelog video", "图文轮播", "创始人口播".
  NOT for: product shoots (viralkey-product-shoot), memes (viralkey-meme), or presenter-free UI demos (viralkey-hook-demo).
argument-hint: "[topic-or-changelog] [--brand <brand-id>] [--asset <ui-screenshot>]"
---

<!-- @generated AI-assisted -->
# Viralkey Social Growth (Slideshows & Founder React)

Organic social content production on Viralkey's cloud studio: multi-slide story carousels (`mode: product-slideshow`) and vertical founder commentary videos (`mode: founder-react`).

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Choose Format & Collect Inputs (Ask at Most 3 Short Questions)
1. **Format**:
   - 4–6 slide vertical photo carousel / TikTok slideshow → `mode: product-slideshow`
   - 9:16 founder/spokesperson reaction or changelog clip → `mode: founder-react`
2. **Topic & Brand**: Core story, news take, user feedback, or shipped feature + optional `brand_id`.
3. **Owned Assets**: Real product UI screenshots/recordings (required for payoff slides/cutaways) and optional spokesperson photo.

## Step 2 — Launch Cloud Black-Box Workflow
- **Remote MCP**: `start_workflow(mode="product-slideshow" | "founder-react", brief="...", brand_id="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode <product-slideshow|founder-react> --brief "<brief>" [--brand <brand_id>] [--asset <path-or-id>] --wait --json`.
- Forward any `waiting_input` checkpoint and resume via `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- Never fabricate fake product UI screenshots or bypass the cloud workflow with raw generation prompts.
- Preserve `request_id` and `workflow_run_id` across retries.
