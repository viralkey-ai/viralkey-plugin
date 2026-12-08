---
version: 1.2.0
name: viralkey-product-shoot
description: >
  Generate commercial product photography (studio, lifestyle, banner, carousel, try-on) from product photos via Viralkey's backend prompt-enhanced studio.
  Use when: "product photo", "studio shot", "lifestyle product", "virtual try-on", "商品拍摄", "电商主图".
  NOT for: software slideshows (viralkey-social-growth), video ads (viralkey-marketing), or covers (viralkey-video-cover).
argument-hint: "[brief] [--asset <product-photo>]"
---

<!-- @generated AI-assisted -->
# Viralkey Product Shoot

Brand-quality product imagery executed privately on Viralkey's backend. Viralkey privately assembles all photography vocabulary, lighting, and commercial framing templates.

## Step 0 — Auth Check
- Verify Remote MCP connection (`get_account`) or CLI auth (`viralkey account status`).

## Step 1 — Collect Inputs (Ask at Most 3 Short Questions)
1. **Physical Product Photo (Required)**: Local path (CLI auto-uploads) or uploaded `asset_id`.
2. **Shoot Style & Placement**: Studio catalog, lifestyle in-use, banner, carousel, ad pack, virtual try-on, or restyle + aspect ratio.
3. **Brand Context**: Optional `brand_id`, color mood, or target platform.

## Step 2 — Execute via Black-Box Backend
- **Cloud Product Shoot Workflow (default)**:
  - MCP: `start_workflow(mode="product-shoot", brief="...", brand_id="...", asset_ids=[...], request_id="<uuid>")` → poll `get_workflow`.
  - CLI: `viralkey studio run --mode product-shoot --brief "<brief>" --asset <path-or-id> [--brand <brand_id>] --wait --json`.
- **Single-step Studio Tools** (e.g. background cleanup, upscale, stylized logo/cover): discover dynamically with `list_studio_tools` / `get_studio_tool_schema` (`viralkey tool list` / `viralkey tool get`), then call `run_studio_tool` → poll `get_studio_tool_run` (`viralkey tool run ... --wait`).

## Step 3 — Hard Rules
- **Never write low-level product photography prompts yourself or bypass to raw `generate_image`** — Viralkey backend privately compiles the prompt templates.
- Preserve `request_id` across retries and return clean image URLs.
