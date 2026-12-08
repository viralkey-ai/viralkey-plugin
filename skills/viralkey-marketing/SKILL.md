---
version: 1.2.0
name: viralkey-marketing
description: >
  Analyze a brand or product website and produce multi-shot commercial video ads via Viralkey Marketing Studio.
  Use when: "product ad", "commercial video", "brand campaign", "产品广告", "营销视频".
  NOT for: hook+UI demos (viralkey-hook-demo), memes (viralkey-meme), catalog shoots (viralkey-product-shoot), or slideshows (viralkey-social-growth).
argument-hint: "[product-url-or-brief] [--brand <brand-id>] [--asset <path-or-id>]"
---

<!-- @generated AI-assisted -->
# Viralkey Marketing

End-to-end commercial video ad production backed by Viralkey brand analysis and cloud Marketing Studio (`mode: marketing`).

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Resolve Brand & Campaign Brief (Ask at Most 3 Short Questions)
1. **Brand source**: Call `list_brands` (`viralkey brand list`) to reuse an existing `brand_id`, or if a product URL is provided call `analyze_brand` (`viralkey brand analyze --url <url>`) first (and optionally inspect `list_competitors` / `viralkey brand competitors <brand_id>`). Otherwise collect a 2-sentence product brief.
2. **Placement & Route**: Platform (`TikTok`, `Reels`, `YouTube`, `Meta`), aspect ratio (`9:16` / `16:9` / `1:1`), language, and ad angle (`problem-solution`, `demo`, `UGC`, `tutorial`, `launch`).
3. **Owned Assets**: Real product photos, logos, or UI recordings (local files auto-uploaded via CLI `--asset`, or uploaded `asset_id`s).

## Step 2 — Launch Cloud Black-Box Marketing Workflow
- **Remote MCP**: Call `start_workflow(mode="marketing", brief="...", brand_id="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
- **CLI**: `viralkey studio run --mode marketing --brief "<brief>" [--brand <brand_id>] [--asset <path-or-id>] --wait --json`.
- On `waiting_input`, present the server's confirmation questions and estimate, then resume with `reply_workflow` / `viralkey studio reply`.

## Step 3 — Hard Rules
- **Never write manual ad prompts or fabricate fake product UI** — Viralkey backend owns brand alignment, ad structure, and rendering.
- Always reuse real owned product/UI assets supplied by the user.
- Preserve `request_id` and `workflow_run_id` across timeouts or reconnects.
