---
name: asset-reference-sheet-generator
description: Generate comprehensive stock asset and reference sheet prompts using FLUX.2 principles. Use when creating character model sheets (front, 3/4, side, back views + close-up facial portraits), props/artifacts turnarounds, fictional sets, real-world location 4-panel reconstructions, moodboards, and inventory stock asset grids.
compatibility: Portable to any agent with local file reading capabilities.
---

# Asset & Reference Sheet Prompt Generator

This skill provides specialized workflows and standardized prompt templates for generating high-consistency reference sheets, character model sheets, prop turnarounds, real-world location reconstructions, moodboards, and stock inventory grids using **FLUX.2** text-to-image prompting principles.

---

## Core Directives & Output Rules

1. **Prop & Object Reference Sheet Structure**:
   - When generating an object or prop reference sheet, it **MUST** feature the **exact same single object** across four standardized panel angles:
     - **Panel 1 (Front View)**: Front elevation / direct frontal perspective.
     - **Panel 2 (Back View)**: Rear elevation / back surface perspective.
     - **Panel 3 (Side View)**: 3/4 isometric profile / side angle showing thickness, spine, and depth.
     - **Panel 4 (In-Use View)**: Functional action perspective showing the object being used in context (e.g. held in hand, opened with inner pages visible, being written in, or actively operated).

2. **Multi-Model / Multi-Option Execution Directive**:
   - When the user asks for **"N options"** or **"N models"** (e.g. *"4 different models of Malu's diary"*):
     - Generate **N separate reference sheet runs** (or N distinct copy-pasteable FLUX.2 prompts / ComfyUI generations).
     - Each individual run produces a complete, standalone 4-view reference sheet (front, back, side, in-use) for **ONE** specific design option or material model.
     - Do **NOT** combine N different object designs into a single 4-panel grid unless explicitly requested as an "inventory stock grid".

3. **FLUX.2 Model & Prompt Writing Alignment**:
   - **Target Model**: Always optimize prompts specifically for **FLUX.2** (pro / max / flex / klein).
   - **Prompt Style**: Adhere strictly to the [`flux-prompt-writing`](file:///c:/Users/franc/OneDrive/Documents/Projects/MinimaxH3VideoPrompter/.agents/skills/flux-prompt-writing/SKILL.md) skill rules:
     - Write in **descriptive, natural prose** (full, structured sentences).
     - Include authentic photography gear, focal lengths, aperture, and natural lighting settings (e.g., `Shot on Hasselblad X2D 100C, 35mm lens, f/8`).
     - Enforce **Positive Framing** (no negative prompts like `"no people"` — write `"empty, peaceful pedestrian pathway"`).
     - Front-load core subject details and layout specifications.

---

## Supported Reference Sheet Categories

1. **Character Model Sheet**: Studio photoshoot layout featuring 3 full-body views (front, side profile, back) on a neutral mid-grey background on the left, plus 2 vertically stacked close-up facial headshots on a clean white background on the right.
2. **Artifacts & Props**: Turnaround of the **same single item** across 4 panels: front view, back view, 3/4 side profile view, and in-use / open action view.
3. **Fictional Environments & Sets**: Multi-angle architecture layout (wide establishing, eye-level perspective, reverse angle, material detail).
4. **Real-World Locations (4-Panel Reconstruction Workflow)**: Web search research to identify the 4 most representative angles of a real-world location and reconstruct them in a 4-panel grid.
5. **Moodboards & Material Sheets**: Visual collage with central mood hero, environmental atmosphere, macro texture panels, and 5-hex-color swatch bar.
6. **Inventory Stock Grids**: Multi-item asset pack layout showcasing multiple distinct matching items arranged side-by-side with uniform studio presentation.

---

## Workflows

### Standard Workflow (Characters, Props, Fictional Sets, Moodboards, Inventory)

1. **Identify Asset Type & Requirements**:
   - Determine target asset type (Character, Prop/Object, Fictional Set, Moodboard, or Inventory Pack).
   - Identify if the user requested multiple design models (N options = N separate reference sheet generations).
   - Gather core subject attributes (materials, colors, typography, theme, style).

2. **Select & Fill Template**:
   - Consult [references/templates.md](file:///c:/Users/franc/OneDrive/Documents/Projects/MinimaxH3VideoPrompter/.agents/skills/asset-reference-sheet-generator/references/templates.md) for the exact formula.
   - For **Props & Objects**, enforce the 4-view structure of the same item (front, back, side, in-use):
     `A professional studio prop reference sheet of the same single item. Clean multi-panel grid layout presenting four views of the exact same object: Panel 1 showing front view, Panel 2 showing back view, Panel 3 showing 3/4 isometric side view, and Panel 4 showing the item in use held in hand or opened in action context. Maintain identical geometry, material textures, colors, and typography across all panels. Neutral studio lighting, solid light grey background, high resolution, sharp focus. Prop details: [PROP_DETAILS].`

3. **Apply FLUX.2 Prompt Optimization**:
   - Ensure descriptive, natural prose.
   - Enforce **Positive Framing** (avoid negative prompts like `"no background"` — write `"solid light grey background"`).
   - Use double quotes `"TEXT"` for visible labels or hex codes `#HEX` for precise color palettes.

4. **Output Final Prompt Package**:
   - Output copy-pasteable FLUX.2 prompts and run generations per model requested.

---

### Real-World Location Reconstruction Workflow

When generating a reference sheet for a **real-world location** (e.g., *Rio de Janeiro Jardim Botânico*, *Kyoto Fushimi Inari*, *Taj Mahal plaza*):

1. **Web Search Research**:
   - Use web search to identify the **4 most iconic, famous, and representative angles/pictures** of the target real-world location.
   - Example search query: `most iconic camera angles views photography of [LOCATION_NAME]`

2. **Extract Panel Views**:
   - Map the 4 representative views into 4 distinct panels:
     - **Panel 1**: Primary iconic landmark view (e.g., main tunnel, facade, central concourse).
     - **Panel 2**: Secondary exterior/gateway perspective (e.g., entrance archway, courtyard).
     - **Panel 3**: Characteristic close-up detail or sculpture (e.g., iconic statue, architectural detail).
     - **Panel 4**: Panoramic / wide contextual landscape view.

3. **Construct FLUX.2 Location Prompt**:
   - Combine the panel descriptions into a unified single FLUX.2 realistic photography reference sheet prompt using the formula:
     ```text
     A professional realistic architectural photograph reference sheet of [LOCATION_NAME]. Clean 4-panel grid layout presenting four iconic representative angles of the site: Panel 1 showing [VIEW_1], Panel 2 showing [VIEW_2], Panel 3 showing [VIEW_3], and Panel 4 showing [VIEW_4]. Maintain exact real-world architectural fidelity, authentic material textures, consistent atmospheric daylighting, and accurate spatial scale across all panels. Solid clean layout, architectural photography style, high resolution, sharp focus, comprehensive location sheet. Shot on Hasselblad X2D 100C, 35mm lens, f/8.
     ```

---

## Core Character Model Sheet Formula

For fast reference, every character sheet MUST use this foundational prompt structure:

```text
A professional realistic photography studio character reference sheet of the same person. Multiple views arranged in a clean studio photoshoot layout: On the left, three full-body standing shots side-by-side on a solid neutral mid-grey background: front view full-body standing facing forward, side profile view full-body standing facing side, and back view full-body standing facing away. On the right, two vertically stacked close-up facial headshot portraits framed in crisp white panels with clean white background: top panel showing a tight frontal facial portrait framing shoulders to head, and bottom panel showing a tight frontal facial portrait. Maintain 100% consistent face geometry, skin texture, eye color, hairstyle, outfit, and accessories across all panels. Clean commercial studio lighting, soft key light, realistic soft shadows beneath feet, sharp camera focus, high resolution, professional photo session model sheet. Shot on Hasselblad X2D 100C, 80mm lens, f/2.8. Character details: [Insert character details here: age, gender, hairstyle/color, clothing, specific features].
```

---

## Reference Manual

For all prompt formulas, parameter options, and full copy-pasteable examples for characters, props, locations, moodboards, and inventory packs, see:
- [templates.md](file:///c:/Users/franc/OneDrive/Documents/Projects/MinimaxH3VideoPrompter/.agents/skills/asset-reference-sheet-generator/references/templates.md)

