# Viralkey Plugin & Skills

Official AI Agent plugin and thin-shell skills for [Viralkey](https://viralkey.ai) (`SPARKLING LAKE TECHNOLOGIES LLC`). Connect any MCP client or coding agent via **Remote MCP** (`https://mcp.viralkey.ai/mcp`) and optional **Viralkey CLI** (`viralkey` / `vk`) to generate images, videos, music MVs, brand ads, memes, hook+UI demos, product shoots, video covers, and remixes.

Compatible with **Cursor**, **Google Antigravity**, **GitHub Copilot**, **ZCode**, **Claude Code**, **OpenAI Codex**, **Claude**, and **ChatGPT**.

## Included Skills (10 Thin Routing Skills)

All creative prompt recipes, brand/ad templates, reference video analysis prompts, and multi-stage studio workflows remain securely on Viralkey's backend. These open-source skills strictly handle intent routing, input collection, CLI/MCP invocation, local HTML/Chromium rendering (for Shorts Studio), and billing idempotency.

| Skill | Use For | Execution Mode |
|---|---|---|
| [`viralkey-media`](./skills/viralkey-media/SKILL.md) | Direct image & video generation across Viralkey's live model catalog | Remote MCP / CLI (`generate`) |
| [`viralkey-shorts-studio`](./skills/viralkey-shorts-studio/SKILL.md) | Presenter-led `9:16` Reels/TikTok/Shorts with owned AI influencers or own recordings | Hybrid Cloud Black-Box Analysis & Media + Local HTML/Chrome/FFmpeg Render (or Cloud `shorts-studio`) |
| [`viralkey-music-mv`](./skills/viralkey-music-mv/SKILL.md) | Full music videos (MV) from an uploaded song or newly generated track | Cloud Studio (`mode: music`) |
| [`viralkey-marketing`](./skills/viralkey-marketing/SKILL.md) | Website brand analysis + multi-shot commercial video ads | Brand API + Cloud Studio (`mode: marketing`) |
| [`viralkey-meme`](./skills/viralkey-meme/SKILL.md) | Brand-native green-screen meme vertical videos & static meme cards | Cloud Studio (`mode: meme-post`) |
| [`viralkey-hook-demo`](./skills/viralkey-hook-demo/SKILL.md) | Vertical 9:16 hook + real owned product UI demo videos | Cloud Studio (`mode: hook-demo`) |
| [`viralkey-product-shoot`](./skills/viralkey-product-shoot/SKILL.md) | Commercial physical product photography via backend prompt enhancement | Cloud Studio / Studio Tools (`product-shoot`) |
| [`viralkey-video-cover`](./skills/viralkey-video-cover/SKILL.md) | Truthful high-CTR YouTube thumbnails & vertical video covers | Cloud Studio (`mode: video-cover`) |
| [`viralkey-video-remix`](./skills/viralkey-video-remix/SKILL.md) | Reference video recreation & multi-scene original spokesperson/short dramas | Cloud Studio (`video-remix` / `original-video`) |
| [`viralkey-social-growth`](./skills/viralkey-social-growth/SKILL.md) | 4–6 slide story carousels (`product-slideshow`) & founder commentary (`founder-react`) | Cloud Studio (`product-slideshow` / `founder-react`) |

## Remote MCP Tools & Slash Prompts (`https://mcp.viralkey.ai/mcp`)

- **Direct Model Primitives**: `list_models`, `get_model_schema`, `get_account`, `estimate_generation`, `generate_image`, `generate_video`, `get_generation`, `list_generations`, `get_asset`
- **Direct Storage Upload**: `create_upload_url`, `finalize_upload` (short-lived signed PUT; no binary base64 over JSON-RPC, never sends OAuth Bearer to storage)
- **Hybrid Cloud Analysis, Characters, Alignment & Black-Box Shorts Production**: `list_influencers`, `analyze_video`, `get_video_analysis`, `generate_shorts_asset`, `generate_shorts_take`, `align_shorts_takes`, `get_shorts_alignment`, `generate_speech`, `generate_music`, `list_audio_presets`
- **Black-Box Studio Tools & Brands**: `list_studio_tools`, `get_studio_tool_schema`, `run_studio_tool`, `get_studio_tool_run`, `list_brands`, `analyze_brand`, `list_competitors`
- **Cloud Studio Workflows**: `list_workflows`, `start_workflow`, `get_workflow`, `reply_workflow`
- **Slash Prompts**: `/generate`, `/shorts`, `/music-mv`, `/marketing-ad`, `/meme-video`, `/hook-demo`, `/product-shoot`, `/video-cover`, `/video-remix`

## Install

### `npx skills` (Cross-Agent)
```bash
npx skills add viralkey-ai/viralkey-plugin
```

### Google Antigravity
```bash
agy plugin install https://github.com/viralkey-ai/viralkey-plugin
```

### Claude Code / OpenAI Codex
```bash
# Claude Code
claude plugin marketplace add viralkey-ai/viralkey-plugin
claude plugin install viralkey@viralkey-plugins

# OpenAI Codex
codex plugin marketplace add viralkey-ai/viralkey-plugin
```

### Cursor / GitHub Copilot / ZCode
Search **Viralkey** in Marketplace or add `https://github.com/viralkey-ai/viralkey-plugin`.

## Validation

```bash
python3 scripts/validate_skills.py
```

## License

[MIT](./LICENSE) — Sparkling Lake Technologies LLC.
