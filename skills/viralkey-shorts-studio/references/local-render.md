<!-- @generated AI-assisted -->
# Local HTML/Chromium & FFmpeg Rendering Playbook (`viralkey-shorts-studio`)

Use this local engineering guide after downloading all generated takes, stills, and BGM from Viralkey Cloud MCP.

## 1. Cloud Alignment & Safe Local Asset Download (Zero Local Whisper)
1. **Always align in Viralkey Cloud first (`align_shorts_takes`)**: Never ask the user to install local Python Whisper or `faster-whisper`. Pass all owned presenter take `asset_id`s (AI takes or uploaded own recordings) + exact `dialogue` + animation `cues[]` to Viralkey Cloud `align_shorts_takes` (poll `get_shorts_alignment` if `status == "running"`).
2. **Consume authoritative cloud outputs**:
   - `voice_master_url`: already silence-trimmed and normalized to **`-14 LUFS`** across all takes.
   - `takes[].picture_url`: trimmed silent video clips with exact `global_start`, `global_end`, `start_frame`, `end_frame`.
   - `words[]`: exact word-level timestamps (`{take_id, word, start_sec, end_sec, start_frame, end_frame}`) for word-highlighted captions.
   - `captions[]`: beat-chunked `1-3` word subtitle blocks.
   - `cues[]`: exact `start_sec` / `start_frame` where every animation beat or layout cut lands.
   - `findings[]`: if a generated take reports `line_not_located`, regenerate **only that single take** once via `generate_shorts_take` and re-run `align_shorts_takes`.
3. **Download locally without OAuth headers**: Save `voice_master_url`, trimmed `takes[].picture_url`, stills, B-roll, and BGM into `./work/assets/` via plain HTTP (`curl -fsSL -o ...`) — **never send any `Authorization: Bearer` header to media/CDN hosts**. Probe widths/heights/fps with `ffprobe` if needed.

## 2. Deterministic `window.seek(t)` HTML/CSS/JS Composition (`1080x1920`)
Build a single self-contained local HTML stage (`stage.html`) served over `127.0.0.1` (avoid `file://` CORS issues with `<video>` and fonts):
- **Pure seek + URL preview contract**: Expose `window.seek(t)` (where `t` is float seconds from `0` to `duration`) AND honor `?t=<seconds>` on load (calling `window.seek(parseFloat(t))` automatically). This lets any coding agent's **built-in browser** (Claude Code / Codex / Cursor / Antigravity) preview exact beats directly at `http://127.0.0.1:<port>/stage.html?t=2.5`. Every transform, opacity, progress bar, spring interpolation, active caption word, and `<video>` `currentTime` MUST be computed deterministically from `t` — never rely on `requestAnimationFrame` or CSS wall-clock transitions!
- **Video sync**: Set each `<video>` element's `currentTime` deterministically (waiting for `seeked` event or decoding video frames cleanly via pre-extracted PNG/JPEG sequences for frame-exact 24/30fps compositing without browser codec jitter).
- **Mobile `9:16` safe zones**: Keep primary headlines, captions, and badges clear of top `10%` (`192px`), bottom `18-20%` (`360px`), and right `14-15%` (`160px`) platform UI chrome.
- **Editorial layout variety (avoid static slides & 10% micro-zooms)**:
  - **Opening hook (0–2.5s)**: High-contrast presenter or visual hook readable even muted.
  - **48/52 horizontal split-screen**: Crisp proof/graphic/still top panel + live presenter below clean seam.
  - **Blurred backdrop + sharp 16:9 letterbox + floating step selector**: Strong mechanism for multi-step tutorials and behind-subject depth without fragile CSS cutout hacks.
  - **Pure white (`#FFFFFF`) floating spotlight card**: Clean macro crop or real product screenshot with subtle spring entrance.
  - **Dark-bezel macOS proof window + live presenter PiP**: Display real product UI recordings/screenshots crisply without distorting aspect ratio.
  - **Smash-cut outro**: Clean typographic closing card (`1.5-2.5s`) matching palette.
- **Kinetic captions**: Bold high-contrast typography (`>= 48px` cap height on `1920px`), `2-5` words per beat chunk, word-level active highlight synced to `words[]`, crisp dark scrim or text shadow over bright backgrounds, positioned cleanly below chin / above bottom safe zone (never covering eyes, mouth, or active hands).

## 3. Mandatory Visual QA & Fast Local Polish Loop
Never encode the full timeline blind:
1. Start a local static server on `127.0.0.1` and capture `8-12` key timestamps covering: opening hook (`0.3s`), every major beat cut (`cue_sec + 0.25s`), split-screen/letterbox/spotlight/PiP midpoints, peak caption density, and outro (`duration - 0.6s`).
   - **Built-in browser QA (zero extra setup)**: Open `http://127.0.0.1:<port>/stage.html?t=<sec>` directly in the agent's built-in browser to inspect beats interactively and take screenshots, OR
   - **Batch contact sheet**: Run a Playwright / headless Chrome script calling `window.seek(t)` to tile all key timestamps into a `4x3` QA contact sheet PNG.
2. Visually inspect every frame:
   - Zero clipped text, overflowing cards, or overlapping badges.
   - Zero caption collision with presenter's face, chin, cap brim, or platform UI chrome.
   - Crisp contrast on both light and dark beats; exact real aspect ratio on UI captures.
   - Clean presenter headroom (eyes around `32-38%` from top) across full-frame and split/PiP states.
3. Fix any visual defects directly in `stage.html` / CSS and reload or re-capture the QA sheet (takes ~3–5 seconds per iteration) until every single beat is spotless.

## 4. Final Frame Render & `-14 LUFS` Audio Mastering (FFmpeg)
1. **Deterministic frame capture**: Step `frame = 0 .. total_frames - 1` (`t = frame / fps`, `fps = 24` for cinematic AI takes or `30` for crisp UI motion) using system Chrome/Edge headless or Playwright Chromium, piping raw/PNG frames directly into FFmpeg (`-c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium`) to create silent `video_only.mp4`.
2. **Audio mix**: Mix `voice_master.wav` (`-14 LUFS`) with optional BGM (from `list_audio_presets` or `generate_music`, `volume=0.14..0.22`, smooth `afade` in/out, sidechain compressed/ducked under speech via FFmpeg `sidechaincompress`) and sparse SFX (`whoosh`, `click`, `pop`, `snap`, `chime` at `volume=0.22..0.35`, delayed precisely to `cue_sec` with `adelay`). Re-verify final mix loudness near `-14 LUFS` (`-16` to `-12.5 LUFS`).
3. **Final mux & automated QA receipt**:
   - Mux `video_only.mp4` + `audio_master.m4a` (`-c:v copy -c:a aac -b:a 192k -movflags +faststart`).
   - Run `ffprobe` (confirm `1080x1920`, expected `fps`, audio stream present) + `ffmpeg -vf blackdetect=d=0.1:pix_th=0.10` (confirm `0` unintended black frames) + `loudnorm` measurement.
   - Deliver the finished local MP4 path together with final script, production note, Title, Caption, and `3-5` focused Hashtags.
