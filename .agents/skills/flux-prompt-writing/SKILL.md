---
name: flux-prompt-writing
description: Write optimized text-to-image prompts for FLUX models (FLUX.1, FLUX.1 Kontext, FLUX.2 pro/max/flex/klein). Use when generating text-to-image stills, crafting photographic or stylized image prompts, rendering text/typography in images, applying camera gear or lighting settings, or translating negative requirements into positive replacements.
compatibility: Portable to any agent or environment that supports reading local markdown skill files.
---

# FLUX Text-to-Image Prompt Writing

This skill provides workflow instructions, structural templates, and rules for generating high-quality, precise text-to-image prompts for the FLUX model family (FLUX.1, FLUX.1 Kontext, FLUX.2 pro/max/flex/klein).

---

## Workflow

1. **Determine Goal & Visual Category**:
   - Photorealistic (gear simulation, lighting, camera settings)
   - Stylized / Artistic (painting, illustration, digital art, style fusion)
   - Typography / Graphic (text rendering, logo, poster, 3D chrome)
   - Image Editing (FLUX.1 Kontext / FLUX.2 image reference)

2. **Compose Using the Universal Prompt Template**:
   ```text
   [SUBJECT], [LOCATION], [STYLE], [CAMERA SETTINGS], [LIGHTING], [COLORS], [EFFECT], [ADDITIONAL ELEMENTS]
   ```

3. **Apply FLUX Language & Structuring Principles**:
   - Write in **descriptive, natural prose** (full sentences) rather than tag soup (`8k, hyperrealistic, masterwork`).
   - Front-load the most critical subject, style, or text elements.
   - For text rendering: Enclose exact wording in quotation marks (`"TEXT"`), describe placement, font style (serif, sans-serif, 3D, neon), and optional HEX color codes (`#HEX`).

4. **Enforce the Positive Replacement Strategy**:
   - FLUX does **not** support negative prompts.
   - Eliminate terms like `"no people"`, `"without cars"`, or `"not dark"`.
   - Replace with positive descriptions of the desired state (e.g., `"empty, solitary pathway"`, `"sun-drenched pedestrian square"`).

5. **Consult Detailed Reference Guide**:
   - Read `references/prompting_guide.md` for in-depth cheat sheets on focal lengths, apertures, lighting types, typography styles, and model-specific nuances.

---

## Core Prompting Rules

### 1. Structure & Formula
- **Start Simple**: Build from `[SUBJECT]` and `[LOCATION]`. Add lighting, camera, and style descriptors only when they meaningfully improve the output.
- **Natural Phrasing**: Use clear prepositions and spatial relationships (e.g., *"standing on a wet cobblestone street at night under warm streetlights"*).

### 2. Text in Images
- Always wrap target text in double quotes: `"OPEN"`, `"COFFEE SHOP"`.
- Front-load text descriptions: Place text instructions early in the prompt.
- Detail font characteristics: e.g., *"bold industrial sans-serif lettering in color #FF5733"*.

### 3. Photography & Gear Control
- Specify real-world gear for authentic photorealism:
  - `Shot on Hasselblad X2D, 80mm lens, f/2.8, natural studio lighting`
  - `Shot on 35mm Kodak Portra 400 film, soft film grain, organic tones`
  - `Shot on Sony A7IV, 85mm f/1.4 lens, shallow depth of field`

### 4. Positive Framing (No Negative Prompts)
| Unwanted Concept | Positive Replacement |
| :--- | :--- |
| `"no crowds" / "no people"` | `"deserted", "empty", "solitary"` |
| `"no modern items"` | `"period-accurate traditional setting"` |
| `"no text"` | `"clean, unmarked, blank surface"` |
| `"not dark"` | `"brightly lit", "sun-drenched"` |

---

## Aspect Ratio Guidelines

| Aspect Ratio | Best Used For |
| :--- | :--- |
| `1:1` | Social media, square avatars, isolated product shots |
| `16:9` | Widescreen headers, presentations, cinematic landscape concepts |
| `9:16` | Mobile vertical screens, story formats, full-body portraiture |
| `3:2` / `4:3` | Standard DSLR/classic photography framing |
| `21:9` | Ultra-wide panoramic vistas & cinematic film stills |

---

## Reference Documentation

For detailed parameter cheat sheets, camera matrices, lighting breakdowns, and advanced usage, refer to:
- [prompting_guide.md](file:///c:/Users/franc/OneDrive/Documents/Projects/MinimaxH3VideoPrompter/.agents/skills/flux-prompt-writing/references/prompting_guide.md)
