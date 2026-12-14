---
name: omni-prompt-writing
description: Write optimized video generation prompts for Google's Gemini Omni and Google Veo (Veo 3.1) models. Use when crafting Ref2Video, text-to-video (T2V), image-to-video (I2V), or multi-turn video edit prompts, focusing on action choreography, camera dynamics, physical realism, lighting atmosphere, audio soundscapes, and character/asset consistency.
---

# Google Gemini Omni & Veo Video Prompt Writing

Gemini Omni Video and Google Veo (Veo 3.1) are multimodal video generation models with deep spatial-temporal reasoning, physics modeling, and native multi-channel audio synthesis.

---

## 1. Core Principles for Gemini Omni & Google Flow (Veo 3.1)

1. **Single-View Reference Conditioning Only (Strictly Ban Multi-Panel Sheets):** Never pass multi-panel character or room sheets into video diffusion models. Multi-panel images cause cross-attention spatial duplication (spawning multiple instances of props) and miscalculate starting focal lengths. Feed strictly **3 single-view images**: Ref 1 (Start Frame / 0.0s), Ref 2 (End Frame / 5.0s–6.0s), and Ref 3 (4K isolated hero prop master).
2. **Single-Object Topological Continuity & Hinge Mechanics:** When animating objects that open (e.g., hardcover books, chests, laptops), explicitly mandate *Single Physical Object Continuity* and define physical hinge rotation (*"front cover lifts along its left spine hinge, rotating 180 degrees right-to-left onto the table"*). Never use detached phrases like *"floats open"*, which cause diffusion models to layer duplicate phantom covers on top of the base object.
3. **Exterior-Only Logo & Blank-Blurred Page Flipping:**
   - Explicitly restrict exterior branding/logos to the outside cover from 0.0s to 3.0s, turning face-down upon opening.
   - Define flipping interior pages during the transition (`3.0s -> 4.5s`) as **unprinted blank cream parchment with natural soft motion blur** (zero internal logos, zero text) to prevent AI texture bleeding.
4. **Dry Studio Isolation Audio Prompting (Zero Negative Audio Leakage):**
   - Multimodal video-to-audio generators synthesize Foley based on tokens mentioned even with `"NO"` (e.g. `"NO clock ticking"`, `"NO wind"` trigger ticking and wind synthesis!).
   - Always prompt audio with **positive-only descriptors in dry studio acoustics**: `Audio: Dry studio isolation. Delicate crystalline magical fairy chime sparkle beginning at 3.0s, accompanied by a soft crisp paper page flip at 4.0s, dissipating completely at 4.8s. Absolute acoustic silence on all other seconds. Zero wind, zero air rush, zero room draft, zero ambient white noise.`
5. **Pacing & Head/Tail Cushion Holds for Seamless Editing:**
   - **Opening / Zoom-In Shots (Intro):** Physical animation completes at **5.0s**, followed by a **1.0-second static tail cushion hold (5.0s to 6.0s)** so the camera is motionless when entering downstream footage.
   - **Closing / Zoom-Out Shots (Outro):** Start with a **1.5-second static head cushion hold (0.0s to 1.5s)** keeping the open book completely motionless before the physical closing begins, providing clean runway for match-cuts and zoom-outs from preceding live-action/animation clips.
6. **Natural Out-of-Frame Cropping (Off-Plane / Viewport Exclusion):**
   - When the camera pushes forward or cranes from a wide establishing shot into a tight close-up / zenith flat-lay, **never force peripheral props (mugs, pencil cups, star figurines, paper boats, lamps) to remain in the frame**.
   - Commanding the model to maintain peripheral objects in a tight shot forces cross-attention layers to drag, migrate, or duplicate them into the narrow crop (spawning duplicate boats or pulling the mug against the book).
   - **Rule:** Explicitly mandate *Natural Out-of-Frame Cropping*: perimeter props stay fixed in their outer physical positions and naturally pass beyond the camera edges as the viewport tightens. In tight end-photograms, NEVER mention off-screen props in text.
7. **Zero Post-Production Meta-Jargon (Prompt Token Hygiene):**
   - Never include downstream NLE software names (`DaVinci Resolve`, `Premiere`, `Final Cut`) or workflow meta-intentions (`"engineered for zoom transition"`, `"canvas to zoom out from"`, `"for the campaign CTA lockup"`) inside generative prompt strings.
   - Generative models cannot interpret post-production software concepts; meta-tokens pollute cross-attention weights and risk generating unintended textual or visual artifacts.
   - **Rule:** Translate all technical post-production needs into direct, observable physical actions: describe the camera movement, static holds, and physical element geometry without referencing external editing tools.

---

## 2. Universal 6-Dimension Prompt Framework

```text
[1. REFERENCE KEYFRAME & ASSET LOCK]
Condition explicitly on Ref 1 (0.0s Start), Ref 2 (5.0s End), and Ref 3 (Hero Asset). Mandate single-object continuity.

[2. CAMERA FRAMING & TRAJECTORY]
Vertical 9:16 / 16:9, starting perspective, deliberate crane/tilt trajectory, and settling point.

[3. SEQUENTIAL ACTION & TIMING]
Exact second-by-second pacing (0.0s–3.0s hero hold -> 3.0s–4.5s opening -> 4.5s–5.0s settle -> 5.0s–6.0s static hold).

[4. LIGHTING & ENVIRONMENT]
Color temperature (e.g. 3400K daylight), diffused illumination across working canvases, specular glints on metallic foil.

[5. SURFACE DYNAMICS & GRAPHICS ISOLATION]
Exterior-only logo constraints, motion-blurred blank flipping parchment, and explicit page layout coordinates.

[6. AUDIO SOUNDSCAPE (DRY STUDIO ISOLATION)]
Positive-only diegetic Foley with exact timestamps. Studio isolation acoustics, pure silence on surrounding seconds.
```

---

## 3. Production Video Prompt Template (6.0s Master Preset)

```text
[Single-Object Continuity & Spine Hinge Mechanics]:
- Single Physical Book Object: There is strictly ONE single continuous book on the table. The book never clones, duplicates, splits, or layers a phantom cover on top of itself.
- Exterior Cover Logo Only: The embossed golden brand logo emblem from Ref 3 exists EXCLUSIVELY on the exterior front cover from 0.0s to 3.0s. Once the cover rotates 180 degrees to the left, the logo turns face-down onto the table and is completely hidden from view. There are ZERO logos and ZERO emblems inside the book.
- Blank Motion-Blurred Flipping Pages (3.0s -> 4.5s): As the book opens, the flipping interior pages are purely blank, warm cream parchment with natural soft motion blur. ZERO internal graphics, ZERO logos, ZERO text on the moving pages while flipping.
- Open Book Settle (4.8s to 6.0s): Settles flat into Ref 2. The title "Chapter 1: The Departure" appears centered in dark brown calligraphy on the left page with blank margin around it. The right page contains a large vertical 9:16 golden border with pure blank cream paper inside (zero text, clean empty canvas).

[Camera Dynamics & Pacing (0.0s -> 6.0s)]:
- 0.0s to 3.0s (Wide Approach & Exterior Logo Showcase): The camera starts wide at the room entrance (Ref 1) and glides smoothly forward toward the desk. The closed book rests quietly, prominently displaying the exterior golden brand logo under morning sunlight for 3.0 full seconds.
- 3.0s to 4.5s (Mechanical Unfold & Boom Up): At 3.0 seconds, the front cover unfolds 180 degrees to the left with delicate golden sparkles. The interior pages fan open as soft, blank motion-blurred cream sheets as the camera cranes upward into a pure 90-degree top-down zenith view over the desk.
- 4.5s to 5.0s (Keyframe Settle): The fluttering blank pages settle completely flat onto the desk, resolving into the crisp layout of Ref 2 at 5.0s.
- 5.0s to 6.0s (1.0-Second Cushion): The camera holds perfectly static on the settled 90-degree zenith view through 6.0s for DaVinci Resolve post-production zoom.

[Lighting & Atmosphere]:
Soft warm morning daylight (3400K) streaming through the window, specular glints on the exterior golden brand logo on the closed cover from 0.0s to 3.0s, and delicate golden sparkles during the book opening.

[Audio Soundscape - SFX ONLY]:
Audio: Dry studio isolation. Delicate crystalline magical fairy chime sparkle beginning at 3.0s, accompanied by a soft crisp paper page flip at 4.0s, dissipating completely at 4.8s. Absolute acoustic silence on all other seconds. Zero wind, zero air rush, zero room draft, zero ambient white noise.
```

---

## 4. Gemini Omni Flash 1.1 Native Tagging & Conditioning Syntax

When interfacing with `gemini-omni-1.1-flash`, use the model's native multimodal role tokens:

### Simple Role Tags
- `<FIRST_FRAME>`: Binds the starting keyframe image. Example: `<FIRST_FRAME> a woman is walking down a sunlit street.`
- `<LAST_FRAME>`: Binds the transition destination keyframe. Must accompany `<FIRST_FRAME>`. Example: `<FIRST_FRAME> <LAST_FRAME> timelapse of clouds rolling over mountains.`
  - **Seamless Loop**: Pass the same image for both: `<FIRST_FRAME> <LAST_FRAME> a magical orb spinning in place.`
- `<IMAGE_REF_N>`: Reference image token (0-indexed). Example: `a warrior in the armor style of <IMAGE_REF_0> holding <IMAGE_REF_1>.`
- `<VIDEO_REF_N>`: Reference video token (0-indexed, ~3s recommended, max 3 recommended). Example: `a dancer performing the choreography in <VIDEO_REF_0>.`

### Structured Prefix Declarations (Complex Scenes)
Declare media bindings at the very start of the prompt:
```text
[# Sources <FIRST_FRAME>@Image1 <LAST_FRAME>@Image2] [# References <IMAGE_REF_0>@Image3 <VIDEO_REF_0>@Video1]
The woman in <VIDEO_REF_0> wears the outfit shown in <IMAGE_REF_0>, walking through the environment transitioning from Image1 to Image2.
```

### Video Extension & Turn-by-Turn Prompting
- **Extension Prompts**: Use `"Extend this video"` or `"The scene continues"`.
- **Reference Preservation**: Omit explicit API `task="extend"` to allow passing new reference images (`--image`) and reference videos (`--video-reference`) during extensions.
- **Turn-by-Turn Multi-Turn**: Use `--previous-interaction-id` to chain edits or extensions without re-uploading source video assets.
- **Editing Rules**: Keep prompts concise (`"Make this video anime"`, `"Change the car color to red"`). Always append `"Keep everything else the same"`.
- **Audio Control**: Keep existing audio by default, or use `--strip-audio` (`-a`) to force Gemini Omni to synthesize a completely new audio soundscape from scratch.

---

## 5. Python CLI Commands & Capabilities Reference

The official implementation lives in `gemini-skills/skills/gemini-omni-flash-api/scripts/`:

1. **`scripts/upload_file.py`**:
   - Uploads media to Google Files API, polls until `ACTIVE`.
   - Warns and recommends pre-processing for videos >25MB.
2. **`scripts/video/inspect_video.py`**:
   - Inspects video duration, resolution, fps, bitrate, audio/video streams via `ffprobe`.
   - Flags: `--json` (parsed summary), `--raw` (full ffprobe JSON dump).
3. **`scripts/video/prep_video.py`**:
   - Trims source video (default first 10s, `--start last` for last 10s, or custom timecodes like `00:03`).
   - Scales to target resolution (`--resolution 1280x720`).
   - Converts frame rate (`--fps 24`).
   - Strips audio (`--strip-audio`).
4. **`scripts/video/generate_video.py`**:
   - **Text-to-Video**: `python generate_video.py "Prompt" --output out.mp4`
   - **First Frame**: `--first-frame start.png`
   - **Interpolation / Loop**: `--first-frame start.png --last-frame end.png`
   - **Image References**: `--image ref1.png --image ref2.png`
   - **Video References**: `--video-reference ref_motion.mp4`
   - **Video Editing**: `--video input.mp4 [--strip-audio]`
   - **Video Extension**: `--extend source.mp4` (or `--previous-interaction-id <ID>`)
   - **Durations**: `--duration <3-10>` (integer seconds).
   - **Resolutions**: `--resolution` (`360p`, `720p`, `1080p`, `4k`).
   - **Aspect Ratios**: `--aspect-ratio` (`16:9`, `9:16`).
   - **Timeouts**: `--timeout <seconds>` (default: 600; use 900+ for 4K / extensions).
   - **Batch Execution**: `--prompts-file prompts.txt --concurrency 3` or `--batch jobs.json --concurrency 3`.

---

## 6. Video Generation Safety Protocol

> [!CAUTION]
> **MANDATORY SAFETY RULE: NEVER launch the create video request automatically.**
> - Under NO circumstances should `generate_video.py` or video generation API requests be executed automatically by the agent.
> - Always prepare the prompt, inspect/prep assets, and formulate the exact command line or batch configuration.
> - Present the planned command to the user and require explicit confirmation before execution.

