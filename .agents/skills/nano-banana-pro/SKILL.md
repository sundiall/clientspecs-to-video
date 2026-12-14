---
name: nano-banana-pro
description: Expert prompt engineering, multi-panel consistency, and structured XML syntax for Google Nano Banana and Nano Banana Pro (Gemini 3 Pro Image).
---

# Google Nano Banana Pro Prompting & Multi-Panel Architecture

Nano Banana Pro (powered by Google Gemini multimodal image generation) uses deep language understanding rather than traditional diffusion tag soup. It processes natural language instructions with **Creative Director prose** and **Structured XML Constraints**.

---

## 1. Core Prompting Principles for Nano Banana Pro

### 1. Creative Director Framing Over Tag Soup
* **Do NOT use comma-separated keywords:** (e.g. `desk, wood, 4k, trending, masterpiece, high quality`).
* **Use full descriptive sentences:** Describe spatial layout, textures, materials, and lighting as a film director or lead art director instructing a physical camera crew.

### 2. Structured XML Blocks for Rigid Adherence
Nano Banana Pro parses semantic XML tags with high fidelity. Use structured blocks:
```xml
<canvas_layout>
Define the physical grid layout, quadrant dimensions, and dividing border lines.
</canvas_layout>

<identity_lock>
Declare explicit physical references, logos, materials, and immutable object constraints.
</identity_lock>

<global_environment>
Define the 3D stage geometry, wall placement, furniture craftsmanship, and directional light vector.
</global_environment>

<panel_quadrants>
<top_left_panel>Camera 1 position, shot angle, focal depth, subject</top_left_panel>
<top_right_panel>Camera 2 position, shot angle, focal depth, subject</top_right_panel>
<bottom_left_panel>Camera 3 position, shot angle, focal depth, subject</bottom_left_panel>
<bottom_right_panel>Camera 4 position, shot angle, focal depth, subject</bottom_right_panel>
</panel_quadrants>
```

---

## 2. Multi-Panel 2x2 Grid Consistency Engine

When generating 4-panel multi-camera reference sheets, enforce:
1. **Explicit Quadrant Allocation:** Assign each camera angle strictly to `<top_left_panel>`, `<top_right_panel>`, `<bottom_left_panel>`, and `<bottom_right_panel>` with thin dividing border lines.
2. **Fixed 3D Coordinate Mapping:** Specify where key furniture pieces live relative to walls (e.g., desk flush against the left French window, chair tucked into desk, bookshelf on right wall).
3. **Single Directional Light Source:** Anchor the light vector to a physical feature (e.g., morning sunlight entering exclusively through the left French window).
4. **Persistent Object Anchors:** Keep prop placements constant across all angles (e.g., fern on window side of desk, brass hourglass at top-right corner, custom book centered).

---

## 3. Conversational Multi-Turn Refinement (Inpainting / Edits)

Nano Banana Pro supports conversational iteration:
* If a generation is 85% accurate, do NOT re-roll from scratch.
* Feed the generated image back into Nano Banana Pro with targeted diff instructions:
  ```text
  "Maintain 100% of the geometry, lighting, and furniture in Top-Left, Top-Right, and Bottom-Right panels. In Bottom-Left panel, adjust the book to be opened 180 degrees flat with gilded page edges."
  ```

---

## 4. Master 2x2 Storybook Studio Template

```xml
<canvas_layout>
A clean, symmetrical 2x2 multi-panel reference contact sheet divided into four equal quadrant panels (Top-Left, Top-Right, Bottom-Left, Bottom-Right) with thin dark separator borders, presenting four synchronized camera perspectives of ONE SINGLE physical 3D interior set.
</canvas_layout>

<identity_lock>
Hero prop is strictly the custom cream leather fairy-tale book from Image Reference 1. Preserve off-white textured leather, brass corner brackets, gold baroque filigree, and the embossed metallic golden brand logo emblem across all panels.
</identity_lock>

<global_environment>
A sunlit garden veranda storybook study with cream plaster walls and herringbone hardwood floor. Flush against the LEFT wall beneath multi-pane French glass window panes sits a handcrafted solid honey-golden American oak desk (5cm thick chamfered top, square 8x8cm timber legs, two brass drawers on the right). Tucked into the desk is a matching honey-oak spindle-back armchair. On the desk sits an antique gooseneck brass reading lamp with amber fluted glass shade, a terracotta potted green fern, a brass hourglass, a folded origami paper boat, and pastel pencils. Directional morning golden sunlight (3300K) streams through the left French window, illuminating prominent glowing golden fairy dust motes floating in the air.
</global_environment>

<panel_quadrants>
<top_left_panel>
Camera 1 (Eye-level 45-degree establishing shot): Framing the honey-oak desk beneath the sunlit left French window, matching spindle-back chair, illuminated brass lamp, closed custom brand book, terracotta fern, and background pendulum clock on the right wall.
</top_left_panel>

<top_right_panel>
Camera 2 (Low-angle macro shot): Looking across the 5cm thick honey-oak desk surface right beside the window sill, focusing on the embossed gold brand emblem on the book cover with morning sunbeams and dense glowing golden stardust particles grazing the leather, with the lamp and fern in background bokeh.
</top_right_panel>

<bottom_left_panel>
Camera 3 (Zenith 90-degree top-down flat-lay): Bird's-eye camera positioned directly above the desk surface, showing the custom brand book opened flat with gilded page edges, flanked by the potted fern, brass lamp base, hourglass, and origami boat.
</bottom_left_panel>

<bottom_right_panel>
Camera 4 (High-angle wide room corner shot): Wide-angle perspective from the opposite room corner, capturing the entire room: the desk and matching chair beneath the left French window, herringbone floor with soft rug, and right bookshelf with grandfather clock, with glowing golden dust motes filling the sunbeams.
</bottom_right_panel>
</panel_quadrants>
```

