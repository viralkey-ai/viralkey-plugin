# Viralkey Skills Cookbook

End-to-end recipes chaining Viralkey's Remote MCP tools and thin CLI commands while keeping all creative prompt compilation server-side.

## 1. Website → Brand Profile + Competitor Scan → Commercial Video Ad

```bash
# 1. Create or reuse a structured brand profile
viralkey brand analyze --url https://acme.ai --json
# -> returns brand.id

# 2. Inspect discovered competitors & matched product lines
viralkey brand competitors <brand_id> --json

# 3. Launch cloud Marketing Studio workflow with owned UI/product assets
viralkey studio run --mode marketing \
  --brand <brand_id> \
  --brief "9:16 TikTok problem-solution launch ad highlighting instant CSV sync" \
  --asset ./ui-demo.mp4 \
  --wait --json
```

## 2. Real Software Screen Recording → 9:16 Hook + UI Demo + Thumbnail

```bash
# 1. Produce vertical Hook + real owned UI demo video
viralkey studio run --mode hook-demo \
  --brand <brand_id> \
  --brief "Stop manually formatting reports — 1-click dashboard export" \
  --asset ./screen-recording.mp4 \
  --wait --json
# -> returns finished deliverable asset_id and URL

# 2. Generate a matching truthful vertical cover from the finished video
viralkey studio run --mode video-cover \
  --brief "9:16 TikTok cover: 1-Click Report Export" \
  --asset <finished_video_asset_id> \
  --wait --json
```

## 3. Uploaded Song → Cloud Music MV (`waiting_input` Checkpoint Flow)

```bash
# 1. Start MV workflow (auto-uploads local MP3 without base64 over RPC)
viralkey studio run --mode music \
  --brief "16:9 neon synthwave narrative MV" \
  --asset ./track.mp3 \
  --wait --json
# Exit code 2 -> prints waiting_question (conversation_id + tool_id)

# 2. Resume after user confirms creative plan
viralkey studio reply \
  --conversation <conversation_id> \
  --tool-id <tool_id> \
  --answers-json '{"confirm":"yes"}' \
  --wait --json
```

## 4. Single-Step Preset Studio Tools (Text & Media)

```bash
# Inspect enabled tools & structured enum options
viralkey tool list
viralkey tool get album_cover

# Run and block until text or media output is ready
viralkey tool run album_cover --brief "Minimalist analog jazz vinyl sleeve" --wait
```

## 5. Hybrid Shorts Studio: Cloud Analysis & Black-Box Media + Local HTML/Chromium Render (MCP)

```text
1. list_influencers(query="eslint")
   -> returns owned influencer_id, portrait_url, reference_url, voice_url
2. create_upload_url + HTTP PUT (no Bearer) + finalize_upload
   -> upload reference clip ./ref.mp4 -> asset_id
3. analyze_video(asset_id=<ref_asset_id>, language="en", request_id=<uuid>)
   -> returns measured shot cuts, keyframes, transcript, chapters, pacing (zero prompt leakage)
4. generate_shorts_asset(kind="studio_room", room_geometry="studio_editing", pose="seated", request_id=<uuid>)
   -> poll get_generation -> room_asset_id
5. generate_shorts_take(kind="talking_head", influencer_id=<id>, room_asset_id=<room_id>, shot_size="medium", dialogue="...", seconds=5, request_id=<uuid>)
   -> poll get_generation -> clean dry talking-head take URL (server-compiled prompt, never exposed)
6. align_shorts_takes(takes=[{id:"take_01", asset_id:<take_id>, dialogue:"..."}], cues=[{beat:"reveal", take_id:"take_01", phrase:"..."}], fps=24, request_id=<uuid>)
   -> cloud word-level Whisper alignment + -14 LUFS voice_master_url + trimmed silent takes + words[]/captions[]/cues[] (zero local Whisper!)
7. list_audio_presets(q="upbeat") -> pick commercial-safe BGM URL (zero credits)
8. Local Built-in Browser + FFmpeg (skills/viralkey-shorts-studio/references/local-render.md)
   -> deterministic window.seek(t) + ?t=<sec> HTML motion/captions -> built-in browser visual QA -> -14 LUFS ducked MP4
```
