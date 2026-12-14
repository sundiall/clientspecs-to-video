---
name: storyboard-keyframe-photograms
description: Expert prompt engineering standard for generating single-canvas first and last keyframe photograms (Frame 0.0s & Frame 5.0s) for video generation, avoiding aspect-ratio split stacks, calendar rotations, spatial prop drift, and forced margin crowding.
---

# Storyboard Keyframe Photograms Standard (First & Last Frames)

This skill governs the prompt architecture for generating standalone **First Photograms (Start Keyframe: Frame 0.0s)** and **Last Photograms (End Keyframe: Frame 5.0s)** for video generation models (Google Flow, Gemini Omni Video, Google Veo, Kling, Runway, Luma).

---

## 1. Core Failure Modes & Spatial Displacements

### Root Cause: Gravitational Prop Inward-Migration in Close-Ups
When transitioning from an establishing shot to a tight macro close-up of a central hero prop (e.g. an open book):
- **Symptom:** Props on the desk (lamp, pencils, star, boat, mug) seem to "gravitate" unnaturally inward toward the book or cluster in the margins.
- **Root Cause:** Mentioning off-screen props in the prompt forces the diffusion/video model to render them inside the frame borders, shrinking and crowding them unnaturally.
- **Rule of Off-Screen Exclusion:** **If an object is naturally cropped outside the camera frame in a tight macro shot, NEVER mention it in the prompt.**

### Shadow Contamination on Composite Surfaces
- **Symptom:** Window mullion/frame diagonal shadow bars falling across open book pages.
- **Why it Fails in Post:** Shadows across the illustration canvas distort keying, color grading, and clean punch-in zoom transitions in DaVinci Resolve.
- **Remedy:** Mandate **even, diffused studio lighting with zero window cast shadows** across the open parchment pages.

---

## 2. DaVinci Resolve Transition Geometry: Tight Macro 90° Orthogonal Zenith

- **Orthogonal Flat-Lay:** Camera sensor is 100% parallel to the desktop surface (zero keystoning/trapezoids).
- **Tight Framing:** The open book fills 80–85% of the vertical frame width, providing maximum resolution for the subsequent video zoom.
- **Clean Surroundings:** Margins show exclusively clean honey-oak wood grain.

---

## 3. Structural XML Template: Tight Macro Zenith Flat-Lay

```xml
<canvas_layout>
A single continuous, full-bleed photograph in vertical 9:16 aspect ratio. Tight macro 90-degree orthogonal zenith flat-lay (bird's-eye camera positioned directly above the open book, looking straight down 100% perpendicular to the pages). Zero perspective keystoning, zero trapezoidal distortion.
Strictly NO split screens, NO 2-tier stacked panels, NO duplicate repeated books, NO mirrored layouts, NO collages. Exactly ONE single open book on the entire canvas.
</canvas_layout>

<davinci_resolve_zoom_geometry>
- TIGHT MACRO FRAMING: The open fairy-tale book fills approximately 82% of the vertical frame width, centered squarely on the honey-oak desk surface.
- The camera sensor is perfectly parallel to the desktop surface, creating an orthogonal, unwarped flat-lay.
- The spine runs strictly VERTICALLY down the center, dividing the book into a symmetrical LEFT PAGE and RIGHT PAGE.
- The right page forms a perfectly rectangular, unwarped parchment canvas framed by baroque gold filigree, engineered specifically for a seamless punch-in zoom transition in DaVinci Resolve.
</davinci_resolve_zoom_geometry>

<tight_framing_and_offscreen_props_rule>
- All other room furniture and desk props (table lamp, pencil holder, origami boat, star figurine, mug, window frame, chair) are naturally cropped completely OUTSIDE the camera frame borders.
- Surroundings: ONLY clean, polished honey-oak desktop wood grain visible in the narrow outer margins around the book edges.
- Strictly NO props, NO lamps, NO stationery floating in or migrating into the frame margins.
</tight_framing_and_offscreen_props_rule>

<lighting_and_shadow_control>
- EVEN, DIFFUSED ILLUMINATION: Soft, warm golden ambient light (3400K) illuminates the entire open book spread uniformly.
- ZERO WINDOW SHADOWS: Strictly NO hard diagonal shadows, NO dark window mullion bars, and NO window pane grid patterns cast across the book pages or parchment. The parchment surface is evenly, flawlessly lit with clean golden specular sheen on the metallic gold filigree and lettering.
- Delicate, luminous golden magical stardust motes float softly above the book surface.
</lighting_and_shadow_control>
```


