# AGENTS.md — `clientspecs-to-video` Multi-Agent Orchestration

This repository uses a 4-stage agent pipeline to turn unstructured client specifications into production prompts, episode manifests, and DaVinci Resolve / Fusion deliverables while keeping all client inputs and outputs out of Git.

---

## Agent Roster

| Stage | Agent Definition | Role | Primary Outputs |
| :---: | :--- | :--- | :--- |
| 1 | [`.agents/agents/spec-ingestor.md`](.agents/agents/spec-ingestor.md) | Ingests PDFs, TXT notes, local Whisper audio transcripts (`.ogg`/`.mp3`), and reference images | `Referencias/SPECS_SUMMARY.md`, `series_manifest.json` |
| 2 | [`.agents/agents/prompt-architect.md`](.agents/agents/prompt-architect.md) | Generates reference sheet, keyframe (`0.0s`/`5.0s`), and video choreography prompts | `Assets/ReferenceSheets/PROMPT_REFERENCE_SHEETS.md`, `Footage/BasePlates/*.md` |
| 3 | [`.agents/agents/template-pipeline-builder.md`](.agents/agents/template-pipeline-builder.md) | Stitches 4K grids, scaffolds episode specs, and automates DaVinci Resolve / Fusion | `Exports/Ep*/pipeline_spec.json`, `Master_Reference_Sheet_4K.png`, timelines |
| 4 | [`.agents/agents/qa-privacy-auditor.md`](.agents/agents/qa-privacy-auditor.md) | Validates pipeline specs, runs script self-checks, and blocks PII/client leaks in Git | Verification report |

---

## Orchestration Rules

1. **Sequential Data Dependencies**: Always run `spec-ingestor` before `prompt-architect`, and `prompt-architect` before `template-pipeline-builder`. Run `qa-privacy-auditor` before any commit or push.
2. **Subagent Delegation**: When running in Antigravity, define and invoke each stage using `define_subagent` / `invoke_subagent` with the corresponding `.agents/agents/<name>.md` system instructions.
3. **Privacy Boundary**: Never commit `Referencias/`, `Assets/`, `Audio/`, `Footage/`, `Exports/`, or `series_manifest.json`. Only generic templates (`*.example.*`), scripts, Fusion macros, skills, and agent definitions belong in Git.
