# CLAUDE.md — Viralkey Plugin & Thin Skills

## Architecture

Open-source thin routing skills and MCP manifests for [Viralkey](https://viralkey.ai). Every skill connects to **Remote MCP** (`https://mcp.viralkey.ai/mcp`) or the thin **Viralkey CLI** (`viralkey` / `vk`).

- **Zero private prompts in client repos**: All creative prompt recipes, 46+ studio skill chapters, and templates remain strictly server-side in `viralkey-api`.
- **Self-contained skills**: Each `skills/viralkey-<name>/` folder is independent (no `../` cross-directory references). Any optional `references/*.md` must contain only public CLI/MCP parameter or troubleshooting docs and be linked from that skill's `SKILL.md`.
- **Single version source of truth**: `VERSION` must match every `SKILL.md` frontmatter and all 7 plugin manifests (`python3 scripts/validate_skills.py`).

## Skill Chaining

Skills pass explicit IDs (`brand_id`, `asset_id`, `workflow_run_id`), never implicit state:

1. `analyze_brand` (`viralkey brand analyze --url <url>`) → returns `brand_id` (+ `list_competitors` / `viralkey brand competitors <brand_id>`).
2. `list_influencers` → returns owned `influencer_id` (portrait, multi-view sheet, voice sample).
3. `create_upload_url` → HTTP PUT (no OAuth Bearer) → `finalize_upload` (`viralkey upload create <file>`) → returns `asset_id` (+ `analyze_video` for structured reference teardown).
4. Consume `brand_id` + `influencer_id` + `asset_id` in `viralkey-shorts-studio` (hybrid cloud black-box `generate_shorts_asset`/`generate_shorts_take` + local HTML/Chromium/FFmpeg render), `viralkey-marketing`, `viralkey-hook-demo`, `viralkey-meme`, `viralkey-product-shoot`, `viralkey-video-cover`, `viralkey-music-mv`, `viralkey-video-remix`, or `viralkey-social-growth`.
