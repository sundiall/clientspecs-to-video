---
name: clientspecs-ingestor
description: |
  Ingests unstructured, multi-format client specifications (PDF scripts, chat logs, local Whisper voice-note transcripts or OGG/MP3 audio, reference images, and brand logos) from a local data lake and synthesizes them into a structured SPECS_SUMMARY.md and series_manifest.json.
---

# Client Specs Ingestor (Multi-Format Data Lake -> Structured Specs)

Use this skill at the start of a video production project to turn raw client briefs into a single source of truth before generating reference sheets, keyframes, video prompts, or DaVinci Resolve timelines.

---

## 1. Expected Local Data Lake Layout

All raw client files live in gitignored directories:
- `Referencias/` — PDF scripts, `.txt` chat exports or transcripts, `.ogg`/`.mp3`/`.wav` voice notes, `.jpeg`/`.png` visual references.
- `Assets/Logos/` — Official brand marks (`.png`, `.webp`, `.svg`, `.xcf`).

---

## 2. Ingestion Workflow

### Step 1: Inventory All Inputs
Scan `Referencias/` and `Assets/` to list every document, audio note, transcript, and image.

### Step 2: Transcribe Voice Notes (Local Whisper Preferred)
If audio files (`.ogg`, `.mp3`, `.wav`) do not have an accompanying `.txt`/`.srt` transcript:
1. **Local Whisper (Recommended)**: Transcribe locally using Whisper (e.g., via `LocalModelsGUI` Whisper backend, `faster-whisper`, or `whisper` CLI) to keep client audio private and offline.
2. **Multimodal Fallback**: If local Whisper is unavailable, inspect the audio directly with the agent's multimodal file reader (`read_file`).

### Step 3: Extract & Reconcile Specifications
Read PDFs, transcripts, chat logs, and reference images, resolving conflicts by timestamp (newer client voice/text feedback overrides older PDF drafts):
- **Campaign & Technical Specs**: Target aspect ratio (e.g., `9:16`), resolution (`2160x3840`), FPS (`30`), and clip durations.
- **Visual & Audio Direction**: Lighting, set materials, color palette, camera movement, and SFX/music rules.
- **Episode Breakdown**: Episode numbers, titles, chapter labels, freeze-frame/outro lines.
- **Brand & Compliance Constraints**: Logo placement, required disclaimers, and forbidden elements.

### Step 4: Emit Structured Outputs
1. Write `Referencias/SPECS_SUMMARY.md` (local, gitignored) following the structure in `SPECS_SUMMARY.example.md`.
2. Update or generate `series_manifest.json` for `scripts/render_series_intro_outro.py`.
3. Hand off to downstream skills:
   - `asset-reference-sheet-generator` / `nano-banana-pro` for reference sheets
   - `storyboard-keyframe-photograms` for start/end keyframes
   - `omni-prompt-writing` / `h3-prompt-writing` / `flux-prompt-writing` for media generation
   - `davinci-resolve-cli` for timeline & render automation
