# Viralkey 插件与技能包

[Viralkey](https://viralkey.ai)（`SPARKLING LAKE TECHNOLOGIES LLC`）官方 AI Agent 插件与薄壳技能套件。通过 **Remote MCP**（`https://mcp.viralkey.ai/mcp`）和可选 **Viralkey CLI**（`viralkey` / `vk`），让 AI 助手直接完成模型生图/生视频、音乐 MV、品牌营销广告、绿幕梗图短视频、Hook+Demo 演示、商品摄影、视频封面与爆款复刻。

一套配置兼容 **Cursor**、**Google Antigravity**、**GitHub Copilot**、**ZCode**、**Claude Code**、**OpenAI Codex**、**Claude** 与 **ChatGPT**。

## 包含的 10 个薄壳场景技能（零提示词暴露）

所有核心创作提示词、视频分析提示词、品牌/广告模板与多步工作流均严格保留在 Viralkey 服务端黑盒执行；开源技能只负责意图分诊、槽位收集、CLI/MCP 调用、本地 HTML/Chromium 渲染编排（Shorts Studio 混合模式）与财务幂等恢复。

| 技能 | 适用场景 | 后端黑盒通道 |
|---|---|---|
| [`viralkey-media`](./skills/viralkey-media/SKILL.md) | 通用生图 / 生视频（动态查模型与实时估价） | Remote MCP / CLI (`generate`) |
| [`viralkey-shorts-studio`](./skills/viralkey-shorts-studio/SKILL.md) | 9:16 口播短视频（AI 网红/自带素材 + 参考拆解 + 本地 HTML 动效字幕精调） | 云端黑盒分析与编导出料 + 本地 Chromium/FFmpeg 渲染（或云端 `shorts-studio`） |
| [`viralkey-music-mv`](./skills/viralkey-music-mv/SKILL.md) | 音乐与完整 MV 制作（已有音频或生成新歌） | 云端工作室 (`mode: music`) |
| [`viralkey-marketing`](./skills/viralkey-marketing/SKILL.md) | 品牌官网分析 + 多镜头商业广告片 | Brand API + 云端工作室 (`mode: marketing`) |
| [`viralkey-meme`](./skills/viralkey-meme/SKILL.md) | 品牌痛点绿幕梗图短视频与静态梗图卡 | 云端工作室 (`mode: meme-post`) |
| [`viralkey-hook-demo`](./skills/viralkey-hook-demo/SKILL.md) | 9:16 吸睛钩子 + 真实产品 UI 演示短视频 | 云端工作室 (`mode: hook-demo`) |
| [`viralkey-product-shoot`](./skills/viralkey-product-shoot/SKILL.md) | 实物商品多模式商业摄影（后端隐藏 Prompt 增强） | 云端工作室 / Studio Tools (`product-shoot`) |
| [`viralkey-video-cover`](./skills/viralkey-video-cover/SKILL.md) | TikTok / Reels / Shorts / YouTube 高点击封面 | 云端工作室 (`mode: video-cover`) |
| [`viralkey-video-remix`](./skills/viralkey-video-remix/SKILL.md) | 参考爆款视频复刻与多镜头原创短剧/口播 | 云端工作室 (`video-remix` / `original-video`) |
| [`viralkey-social-growth`](./skills/viralkey-social-growth/SKILL.md) | 4–6 页故事图文轮播与创始人热点/更新口播 | 云端工作室 (`product-slideshow` / `founder-react`) |

## Remote MCP 能力总览（`https://mcp.viralkey.ai/mcp`）

- **底层模型原语（9 个）**：`list_models`、`get_model_schema`、`get_account`、`estimate_generation`、`generate_image`、`generate_video`、`get_generation`、`list_generations`、`get_asset`
- **本地文件直传（2 个）**：`create_upload_url`、`finalize_upload`（短期签名 PUT 直传存储，不走 JSON-RPC base64，绝不向存储域名透传 OAuth Bearer）
- **云端黑盒分析、角色目录、词级对齐与 Shorts 出料（10 个）**：`list_influencers`、`analyze_video`、`get_video_analysis`、`generate_shorts_asset`、`generate_shorts_take`、`align_shorts_takes`、`get_shorts_alignment`、`generate_speech`、`generate_music`、`list_audio_presets`
- **黑盒增强工具与品牌（7 个）**：`list_studio_tools`、`get_studio_tool_schema`、`run_studio_tool`、`get_studio_tool_run`、`list_brands`、`analyze_brand`、`list_competitors`
- **云端工作室工作流（4 个）**：`list_workflows`、`start_workflow`、`get_workflow`、`reply_workflow`
- **斜杠快捷入口（9 个）**：`/generate`、`/shorts`、`/music-mv`、`/marketing-ad`、`/meme-video`、`/hook-demo`、`/product-shoot`、`/video-cover`、`/video-remix`

## 安装方式

```bash
# 跨 Agent 技能安装
npx skills add viralkey-ai/viralkey-plugin

# Google Antigravity
agy plugin install https://github.com/viralkey-ai/viralkey-plugin

# Claude Code
claude plugin marketplace add viralkey-ai/viralkey-plugin
claude plugin install viralkey@viralkey-plugins

# OpenAI Codex
codex plugin marketplace add viralkey-ai/viralkey-plugin
```

## 校验与防泄密门禁

```bash
python3 scripts/validate_skills.py
```

## 开源协议

[MIT](./LICENSE) — Sparkling Lake Technologies LLC.
