# Short Audio / Video Studio

A fully self-contained, single-HTML browser tool for turning a Markdown script into a narrated short video — no server, no install, no API keys stored anywhere outside your browser session.

---

## Overview

The studio takes a structured Markdown script and walks you through five stages:

```
Script → TTS audio per scene → Stitch WAV → Preview → Record WebM
```

Everything runs in the browser. The finished file is a `.webm` you can upload directly to YouTube Shorts (9:16) or as a standard video (16:9).

---

## Getting Started

Open `quantum-computing-audio.html` in any modern Chromium-based browser (Chrome, Edge, Arc). Firefox works for most features but WebM recording quality is better in Chromium.

You need a **Phonon Studio / ElevenLabs API key** — paste it into the key field at the top. The key is stored only in memory for the current session.

---

## Step 1 — Write or Load Your Script

### Markdown format

The studio parses a Markdown file of `## Heading` sections. Each section becomes one scene.

```markdown
## Hook
Your opening hook text here — this is what appears on screen.
> This is the TTS override — spoken aloud but not shown on screen.

## Scene Title
Text shown on the card and spoken aloud.
> Optional TTS override if you want different wording for the voiceover.

## Call to Action
Final scene.
```

**Rules:**
- Each `## heading` = one scene.
- Body text = displayed on screen AND spoken (unless a `>` override is present).
- Lines starting with `>` replace the TTS text only — the display text stays as-is.
- The first scene is the **Hook** (special opening card). The last scene is the **CTA** (call to action card).

### Loading options

| Option | How |
|---|---|
| Paste & load | Paste Markdown into the text area, click **▶ Load Scenes** |
| Sample scripts | Pick from the **Sample** dropdown (Docker, Quantum, etc.) |
| AI-generated | Type a topic into **✨ Generate Script**, choose a model, click **Generate** |
| From URL | Paste any article or docs URL, click **🔗 Fetch & Script** — the AI summarises it into a 13-scene script |
| Download script | Click **⬇ .md** to save the current script to disk |

---

## Step 2 — Generate Audio

### Voice selection

Choose a global voice from the **Voice** dropdown before generating. All scenes use this voice unless overridden per-scene.

### Generate

Click **▶ Generate All Scenes** to synthesise TTS audio for every scene in sequence. A progress bar shows overall completion.

- Each scene card shows its status: generating → ready (green) / error (red).
- Click **⏹ Stop** at any time to cancel the queue.
- Regenerate a single scene by clicking **▶** on its individual card.
- Toggle **Speak questions** to include or skip the question/heading line in the voiceover.

### Per-scene controls

Each scene card has:
- **▶ Play** — listen to the generated clip.
- **▶ Regenerate** — re-synthesise just that scene.
- **⬇** — download the scene audio as WAV.
- **Image picker** — assign a custom image to this scene (used in Image + Audio layout).

---

## Step 3 — Stitch Audio

Click **⬇ Stitch All → WAV** once all scenes are generated (button enables automatically).

This concatenates every scene clip into a single continuous audio track.

The stitched track appears in the **Complete audio track** player. From there you can:
- Listen to the full track.
- Download as **WAV** or **MP3**.
- Export **SRT** subtitles (one entry per scene, timed to scene boundaries).

---

## Step 4 — Generate Metadata (optional)

The **🎯 Generate hashtags, tags & description** panel uses AI to produce YouTube-ready metadata from your script.

Click **✨ Generate**, then copy hashtags, tags, and description individually.

---

## Step 5 — Build the Video

The **🎬 Short video builder** renders your audio + animated scene cards to a canvas and records the result as WebM.

### Workflow inside the video builder

1. If you haven't generated audio yet, use the **▶ Generate All Scenes** and **⬇ Stitch All → WAV** shortcut buttons at the top of the builder section.
2. Configure options (see below).
3. Click **👁 Preview** to watch before recording — keep the tab in focus.
4. Click **▶ Generate & Record** to produce the final WebM.
5. When recording finishes, a **⬇ Download** button appears.

### Format

| Setting | Description |
|---|---|
| 📱 Shorts 9:16 | Vertical 1080 × 1920 — YouTube Shorts, TikTok, Instagram Reels |
| 🖥 Video 16:9 | Landscape 1920 × 1080 — standard YouTube video |

### Layout

| Layout | Description |
|---|---|
| Q&A Split | Question at top, animated answer text below — classic Shorts format |
| Bold Statement | Large centred text, bold typography |
| Minimal | Clean single-line text with accent colour |
| 🖼 Image + Audio | Full-bleed scene image with audio narration |

### Image + Audio layout

Enable the **🖼 Auto-embed images** checkbox to load a whole folder of scene images at once.

- Click **📂 Select folder…** and pick the folder containing your scene images.
- Files are sorted by filename (numeric order) and assigned to scenes in order — so name them `00_hook.png`, `01_intro.png`, … `12_cta.png`.
- Click **✕ Clear all** to unassign all images.
- You can still assign images per-scene manually from each scene card.

**Image style** (animation applied to each image on entry):

| Style | Effect |
|---|---|
| — None | Static, no animation |
| Fade in | Image fades from transparent to opaque |
| Slide from left | Image slides in from the left edge |
| Slide from right | Image slides in from the right edge |
| Slide up | Image rises up from below |
| Slide down | Image drops down from above |
| Zoom in | Image scales 60% → 100%, fades in |
| Zoom out | Image scales 140% → 100%, fades in |
| Ken Burns | Continuous slow pan + 6% zoom across the whole scene |

Entrance animations complete over the first 30% of each scene's duration, then hold. Ken Burns runs continuously for the full scene.

### Theme

Click any colour swatch in **Theme** to lock the entire video to that palette. Leave all unselected for per-scene colour rotation.

### Branding

- **@YourChannel** — type your channel handle; it appears as a text overlay in the top-right corner.
- **🖼 Logo** — upload a PNG or SVG; it replaces the text overlay with your logo image.

### Visual options

| Toggle | Effect |
|---|---|
| 🎵 Waveform viz | Animated frequency bars at the bottom of each frame |
| 🔤 Sync display & audio | Display text matches the `>` TTS override lines exactly |
| ⚡ Instant text | Show full answer text at once instead of word-by-word streaming |

### Background music

Load an optional audio file under **🎵 Background Music**. It loops under your narration. Use the volume slider to mix it at the right level (default 30%).

---

## Tips & Gotchas

**Always stitch before recording.** The recorder needs the stitched WAV to measure scene timings. If you regenerate any scene, re-stitch before recording again.

**Keep the tab focused during recording.** Browsers throttle background canvas operations, which can cause dropped frames.

**Image naming convention.** For auto-embed to assign images in the right order, prefix filenames with two-digit scene numbers: `00_`, `01_`, …, `12_`. Use the included helper script to create placeholder files:

```bash
./create_placeholder_images.sh my_image_filenames.txt my_images_dir/
```

**AI script generation.** The AI generators produce 13-scene scripts with a Hook and CTA scene at each end — the standard Shorts format. Edit the Markdown freely before loading scenes.

**SRT export.** The subtitle timings are derived from actual TTS audio durations, not estimates, so they sync accurately when used as a sidecar file on YouTube.

---

## File Reference

| File | Purpose |
|---|---|
| `quantum-computing-audio.html` | The studio itself — open this in a browser |
| `docker-mastery.md` | 13-scene Docker Mastery lecture script |
| `attention-all-you-need.md` | 13-scene "Attention Is All You Need" / Transformer lecture |
| `pentest-salesforce.md` | 13-scene Web App Pen Testing / Salesforce lecture |
| `unix-fundamentals.md` | 13-scene UNIX Fundamentals lecture |
| `IMAGE-GEN.md` | AI image generation prompt guide for Docker lecture |
| `ATTENTION-IMAGE-GEN.md` | AI image generation prompt guide for Attention lecture |
| `create_placeholder_images.sh` | Creates empty placeholder PNG files from a filename list |
| `*_image_filenames.txt` | Filename lists for each lecture (use with the script above) |

---

## Browser Requirements

- **Recommended:** Chrome 112+ or Edge 112+ (best WebM codec support)
- **Minimum:** Any browser supporting `MediaRecorder`, `AudioContext`, `canvas.captureStream`, and `webkitdirectory` file input
- No extensions, no Node, no build step — just open the HTML file
