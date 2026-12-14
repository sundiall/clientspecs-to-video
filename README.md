# clientspecs-to-video

An agentic, end-to-end video production pipeline that converts unstructured, multi-format client specifications into identity-consistent reference sheets, AI-generated keyframes and video plates, and automated **DaVinci Resolve Studio / Fusion** deliverables.

---

## Pipeline Overview

```mermaid
flowchart LR
    A["Multi-Format Data Lake<br/>(PDF, TXT, OGG Audio, Images, Logos)"] --> B["Reference Sheets<br/>(Nano Banana Pro + Stitcher)"]
    B --> C["Keyframe Photograms<br/>(Frame 0.0s & 5.0s)"]
    C --> D["Video Generation<br/>(Gemini Omni / Veo / MiniMax H3 / FLUX)"]
    D --> E["DaVinci Resolve & Fusion<br/>(Planar Track, Corner Pin, 4K 9:16 Render)"]
```

### 1. Multi-Format Client Data Lake & Spec Ingestion
Real-world client briefs rarely arrive as clean JSON. This workflow uses [`clientspecs-ingestor`](.agents/skills/clientspecs-ingestor/SKILL.md) to ingest a local, gitignored data lake (`Referencias/` and `Assets/`) combining:
- **Scripts & Storyboards (`.pdf`)** — narrative structure, episode breakdowns, dialogue, and pacing.
- **Feedback & Chat Logs (`.txt`)** — client revisions, scene notes, and producer direction.
- **Voice-Note Instructions (`.ogg` / audio)** — spoken client/director feedback transcribed **locally using Whisper** (e.g., via [LocalModelsGUI](https://github.com/) or `faster-whisper`) to keep client audio offline, or inspected multimodally to extract creative adjustments, timing cues, and tone changes.
- **Visual References & Brand Assets (`.jpeg`, `.png`, `.webp`, `.xcf`)** — location photos, moodboards, and official brand logos.

The ingestor reconciles all sources into a structured `Referencias/SPECS_SUMMARY.md` (see [`SPECS_SUMMARY.example.md`](SPECS_SUMMARY.example.md)) and `series_manifest.json`.

### 2. Reference Sheet Creation & Stitching
- **Prompting Standards**: Uses [`asset-reference-sheet-generator`](.agents/skills/asset-reference-sheet-generator/SKILL.md) and [`nano-banana-pro`](.agents/skills/nano-banana-pro/SKILL.md) to produce 2x2 multi-panel, identity-locked character, prop, and environment reference sheets.
- **Automated 4K Grid Stitcher**: [`scripts/stitch_reference_sheet.py`](scripts/stitch_reference_sheet.py) combines discrete image plates into a master 4K UHD (`3840x2160`) reference sheet with `2x2`, `1x4`, `4x1`, or `auto` layouts, configurable gaps, padding, and panel labels.

### 3. Keyframe Photograms & Video Prompt Engineering
- **First/Last Frame Photograms**: [`storyboard-keyframe-photograms`](.agents/skills/storyboard-keyframe-photograms/SKILL.md) enforces single-canvas start (`0.0s`) and end (`5.0s`) keyframe generation without split-stack artifacts or prop drift.
- **Still & Video Prompting Skills**:
  - [`flux-prompt-writing`](.agents/skills/flux-prompt-writing/SKILL.md) — FLUX.1 / FLUX.2 still generation.
  - [`omni-prompt-writing`](.agents/skills/omni-prompt-writing/SKILL.md) & [`gemini-omni-flash-api`](.agents/skills/gemini-omni-flash-api/SKILL.md) — Gemini Omni & Veo 3.1 video generation, first/last-frame transitions, video editing, and `ffmpeg` pre-processing.
  - [`h3-prompt-writing`](.agents/skills/h3-prompt-writing/SKILL.md) — MiniMax H3 multimodal video and diegetic soundscape prompts.

### 4. DaVinci Resolve Studio & Fusion Automation
- **Fusion Compositing Template**: [`Fusion/BookPageInsert_Template.setting`](Fusion/BookPageInsert_Template.setting) provides a reusable `GroupOperator` macro (`PlanarTracker`, `CornerPin`, `ColorCorrector`, `TextPlus`, `Merge`) configured for **2160x3840 (Vertical 4K 9:16)** compositing.
- **Series Manifest & Spec Generator**: [`scripts/render_series_intro_outro.py`](scripts/render_series_intro_outro.py) reads [`series_manifest.example.json`](series_manifest.example.json) (or your local `series_manifest.json`), scaffolds episode directories, checks `DaVinciResolveScript` connectivity, and outputs per-episode `pipeline_spec.json` files.
- **DaVinci Resolve CLI**: [`davinci-resolve-cli`](.agents/skills/davinci-resolve-cli/SKILL.md) ([`davinci_cli.py`](.agents/skills/davinci-resolve-cli/scripts/davinci_cli.py)) automates project scaffolding, timeline creation, EDL/Marker CSV export, and project archiving.

---

## Repository Structure

```text
clientspecs-to-video/
├── .agents/
│   ├── agents/                         # Modular multi-agent definitions
│   │   ├── spec-ingestor.md
│   │   ├── prompt-architect.md
│   │   ├── template-pipeline-builder.md
│   │   └── qa-privacy-auditor.md
│   └── skills/                         # Pipeline-specific AI agent skills
│   ├── asset-reference-sheet-generator/
│   ├── clientspecs-ingestor/
│   ├── davinci-resolve-cli/
│   ├── flux-prompt-writing/
│   ├── gemini-omni-flash-api/
│   ├── h3-prompt-writing/
│   ├── nano-banana-pro/
│   ├── omni-prompt-writing/
│   └── storyboard-keyframe-photograms/
├── Fusion/
│   └── BookPageInsert_Template.setting # DaVinci Fusion macro (2160x3840 9:16)
├── scripts/
│   ├── render_series_intro_outro.py    # Episode spec & DaVinci harness
│   └── stitch_reference_sheet.py       # 4K multi-panel reference grid stitcher
├── series_manifest.example.json        # Example multi-episode manifest
├── SPECS_SUMMARY.example.md            # Example consolidated spec summary
├── .gitignore                          # Excludes Referencias/, Assets/, Audio/, Footage/, Exports/
├── AGENTS.md                           # Multi-agent orchestration guide
└── README.md
```

> **Note:** Client inputs and generated media (`Referencias/`, `Assets/`, `Audio/`, `Footage/`, `Exports/`, and `series_manifest.json`) are intentionally excluded via `.gitignore`.

---

## Quick Start

### Prerequisites
- Python 3.10+
- `Pillow` (for `stitch_reference_sheet.py`)
- `google-genai` and `ffmpeg` (optional, for `gemini-omni-flash-api` video scripts)
- **DaVinci Resolve Studio** with External Scripting enabled (*Preferences > System > General > External scripting using: Local*)

### 1. Configure Your Series Manifest
Copy the example manifest and customize your episodes:
```bash
cp series_manifest.example.json series_manifest.json
```

### 2. Scaffold Episode Slots & Generate Specs
```bash
# Check DaVinci Resolve Studio scripting connection
python scripts/render_series_intro_outro.py --status

# Create episode directories and generate pipeline_spec.json for all episodes
python scripts/render_series_intro_outro.py --all
```

### 3. Stitch a 4K Reference Sheet
```bash
# Run built-in self-test
python scripts/stitch_reference_sheet.py --test

# Stitch 4 plates into a 2x2 4K reference sheet
python scripts/stitch_reference_sheet.py -i plate1.png plate2.png plate3.png plate4.png -l "01 FRONT" "02 MACRO" "03 ZENITH" "04 WIDE" -o Assets/ReferenceSheets/Master_4K.png
```

---

## Agent Architecture

See [`AGENTS.md`](AGENTS.md) for the full orchestration contract across the 4 modular agents in `.agents/agents/`:
1. **`spec-ingestor`** — Ingests `Referencias/` (PDF, TXT, local Whisper `.ogg` transcripts, images) -> `Referencias/SPECS_SUMMARY.md` + `series_manifest.json`.
2. **`prompt-architect`** — Generates identity-locked reference sheet, `0.0s`/`5.0s` keyframe, and video/SFX prompts.
3. **`template-pipeline-builder`** — Stitches 4K reference grids, scaffolds `Exports/Ep*/pipeline_spec.json`, and drives DaVinci Resolve / Fusion.
4. **`qa-privacy-auditor`** — Runs script checks and audits `git status` / `git grep` to prevent client PII or media leaks.

---

## Included Agent Skills

| Skill | Purpose |
| :--- | :--- |
| `clientspecs-ingestor` | Multi-format datalake ingestion (PDF, TXT, local Whisper audio, images) -> `SPECS_SUMMARY.md` |
| `asset-reference-sheet-generator` | Multi-panel character, prop, and location reference sheet prompts |
| `nano-banana-pro` | Structured XML prompting for Gemini 3 Pro Image / Nano Banana Pro |
| `storyboard-keyframe-photograms` | Single-canvas `0.0s` / `5.0s` keyframe photogram rules |
| `flux-prompt-writing` | Optimized text-to-image prompts for FLUX models |
| `omni-prompt-writing` | Video choreography & soundscape prompts for Gemini Omni & Veo 3.1 |
| `gemini-omni-flash-api` | `google-genai` SDK workflows & `ffmpeg` video pre-processing |
| `h3-prompt-writing` | Multimodal video + audio prompts for MiniMax H3 |
| `davinci-resolve-cli` | DaVinci Resolve Studio timeline, marker, and project automation |
