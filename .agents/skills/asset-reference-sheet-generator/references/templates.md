# Asset & Reference Sheet Prompt Templates (FLUX.2 Framework)

This document provides standardized prompt templates for generating high-consistency reference sheets, model sheets, asset inventories, and moodboards using **FLUX.2** text-to-image prompting guidelines.

> [!IMPORTANT]
> **Single Output Standard**: By default, generate **ONLY ONE single realistic photography reference sheet prompt** formatted for **FLUX.2** using camera gear and natural lighting specifications. Do not generate multiple prompt options or non-photographic variations unless explicitly requested.

---

## 1. Character Reference Sheet Template

Use this structure to generate multi-angle character model sheets with strict identity and costume consistency across all panels using the standard 5-panel realistic photography studio photoshoot layout.

### Template Formula
```text
A professional realistic photography studio character reference sheet of the same person. Multiple views arranged in a clean studio photoshoot layout: On the left, three full-body standing shots side-by-side on a solid neutral mid-grey background: front view full-body standing facing forward, side profile view full-body standing facing side, and back view full-body standing facing away. On the right, two vertically stacked close-up facial headshot portraits framed in crisp white panels with clean white background: top panel showing a tight frontal facial portrait framing shoulders to head, and bottom panel showing a tight frontal facial portrait. Maintain 100% consistent face geometry, skin texture, eye color, hairstyle, outfit, and accessories across all panels. Clean commercial studio lighting, soft key light, realistic soft shadows beneath feet, sharp camera focus, high resolution, professional photo session model sheet. Shot on Hasselblad X2D 100C, 80mm lens, f/2.8. Character details: [CHARACTER_DESCRIPTION].
```

### Character Slot Parameters (`[CHARACTER_DESCRIPTION]`)
- **Demographics & Physique**: Age, gender, height/build, ethnicity, distinctive physical features.
- **Hair & Eyes**: Exact hairstyle, hair color, eye color, facial hair (if any).
- **Clothing & Wardrobe**: Tops, pants/skirt, footwear, bags/accessories, exact color palette.
- **Photography & Lighting**: Studio lighting atmosphere, softbox key lighting, realistic skin detail.

### Example Character Prompts

#### Modern Creative Professional
```text
A professional studio photography character reference sheet of the same person. Multiple views arranged in a clean studio photoshoot layout: On the left, three full-body standing shots side-by-side on a solid neutral mid-grey background: front view full-body standing facing forward, side profile view full-body standing facing side, and back view full-body standing facing away. On the right, two vertically stacked close-up facial headshot portraits framed in crisp white panels with clean white background: top panel showing a tight frontal facial portrait framing shoulders to head, and bottom panel showing a tight frontal facial portrait. Maintain 100% consistent face geometry, skin texture, eye color, hairstyle, outfit, and accessories across all panels. Clean commercial studio lighting, soft key light, realistic soft shadows beneath feet, sharp camera focus, high resolution, professional photo session model sheet. Character details: 26-year-old Hispanic woman with shoulder-length wavy dark brown hair, warm brown eyes, subtle silver hoop earrings, wearing a crisp white button-up linen shirt, dark indigo denim trousers, brown leather sandals, holding a beige canvas tote bag and a cream sketchbook.
```

#### Tactical Urban Explorer
```text
A professional studio photography character reference sheet of the same person. Multiple views arranged in a clean studio photoshoot layout: On the left, three full-body standing shots side-by-side on a solid neutral mid-grey background: front view full-body standing facing forward, side profile view full-body standing facing side, and back view full-body standing facing away. On the right, two vertically stacked close-up facial headshot portraits framed in crisp white panels with clean white background: top panel showing a tight frontal facial portrait framing shoulders to head, and bottom panel showing a tight frontal facial portrait. Maintain 100% consistent face geometry, skin texture, eye color, hairstyle, outfit, and accessories across all panels. Clean commercial studio lighting, soft key light, realistic soft shadows beneath feet, sharp camera focus, high resolution, professional photo session model sheet. Character details: 30-year-old athletic male explorer with short cropped black hair, neatly groomed short beard, hazel eyes, wearing a dark olive tactical utility jacket, charcoal grey cargo trousers, dark brown leather boots, subtle facial freckles, holding a slim black hardbound field journal.
```

---

## 2. Artifact & Prop Reference Sheet Template

Use this structure for objects, books/diaries, tools, weapons, equipment, and personal items.

> [!IMPORTANT]
> **Single Item Across 4 Views**: Every prop reference sheet features the **exact same object** across 4 angles: Front View, Back View, 3/4 Side View, and In-Use Action View.
> **Multi-Option Request Rule**: If the user requests N design options/models (e.g. *"4 models of Malu's diary"*), generate **N separate reference sheet runs/prompts**, one per model variant.

### Template Formula
```text
A professional studio prop reference sheet of the same item. Clean four-panel grid layout presenting the exact same object across four distinct angles: Panel 1 showing the front elevation view, Panel 2 showing the back elevation view, Panel 3 showing a 3/4 isometric side view showing depth and spine, and Panel 4 showing the item in use being held in hand or opened in active context. Maintain identical geometry, material textures, scale, typography debossing, and color palette across all panels. Neutral studio softbox lighting, solid light grey background, crisp product design model sheet, high resolution, sharp focus. Prop details: [PROP_DESCRIPTION].
```

### Example Prop Prompt (Malu's Diary Single Model Reference Sheet)
```text
A professional studio prop reference sheet of the same item. Clean four-panel grid layout presenting the exact same object across four distinct angles: Panel 1 showing the front elevation view of a matte black hardbound Moleskine diary with 'Malu' debossed in gold foil lettering across the cover center, Panel 2 showing the back elevation view of the matte black diary with black satin ribbon hanging, Panel 3 showing a 3/4 isometric side profile view showing page thickness and spine binding, and Panel 4 showing the diary in use open on a wooden desk with a hand holding a gold fountain pen writing on cream pages. Maintain identical geometry, material textures, scale, gold foil typography, and color palette across all panels. Neutral studio softbox lighting, solid light grey background, high resolution, sharp focus. Prop details: Classic black Moleskine journal with gold foil 'Malu' lettering.
```

---

## 3. Environment & Set Reference Sheet Templates

### A. Fictional / Concept Set Sheet
```text
A professional environment reference sheet of the same location. Multi-angle grid layout featuring four distinct views: wide establishing shot, medium eye-level perspective, reverse angle view, and a close-up architectural material detail panel. Maintain identical architectural geometry, lighting mood, color palette, and atmospheric conditions across all panels. Consistent daylight illumination, clean presentation board format, high resolution, sharp focus. Environment details: [LOCATION_DESCRIPTION].
```

### B. Real-World Reference Location Sheet (4-Panel Reconstruction Workflow)
When the target environment is a real-world location, the prompt must reconstruct the **4 most iconic / representative angles** of that location based on real photography.

#### Real-World Location Formula
```text
A professional architectural reference sheet of [REAL_WORLD_LOCATION_NAME]. Clean 4-panel grid layout presenting four iconic representative angles of the site: Panel 1 showing [VIEW_1_DESCRIPTION], Panel 2 showing [VIEW_2_DESCRIPTION], Panel 3 showing [VIEW_3_DESCRIPTION], and Panel 4 showing [VIEW_4_DESCRIPTION]. Maintain exact real-world architectural fidelity, authentic material textures, consistent atmospheric daylighting, and accurate spatial scale across all panels. Solid clean layout, architectural photography style, high resolution, sharp focus, comprehensive location sheet.
```

#### Example Real-World Location Prompt (Kyoto Fushimi Inari)
```text
A professional architectural reference sheet of Fushimi Inari Shrine in Kyoto. Clean 4-panel grid layout presenting four iconic representative angles of the site: Panel 1 showing the famous dense vermilion Torii gate tunnel pathway with sunbeams filtering through, Panel 2 showing the grand Romon Gate entrance at the shrine base, Panel 3 showing a close-up of a stone fox guardian statue with a red bib, and Panel 4 showing a panoramic wide view of the forested mountain trail winding through Torii gates. Maintain exact real-world architectural fidelity, authentic material textures, consistent atmospheric daylighting, and accurate spatial scale across all panels. Solid clean layout, architectural photography style, high resolution, sharp focus, comprehensive location sheet.
```

---

## 4. Moodboard & Style Reference Sheet Template

Use this structure for visual research, aesthetic direction, color swatches, and material texture studies.

### Template Formula
```text
A professional visual moodboard and aesthetic reference sheet. Arranged in a clean multi-panel collage layout: central key mood image, three secondary environmental atmosphere panels, a texture macro detail panel showing [TEXTURE_MATERIALS], and a five-color palette swatch bar at the bottom featuring hex colors [COLOR_HEX_CODES]. Unified visual direction, coherent aesthetic tone, professional creative agency presentation board, high resolution, sharp focus. Moodboard concept: [MOODBOARD_CONCEPT].
```

### Example Moodboard Prompt
```text
A professional visual moodboard and aesthetic reference sheet. Arranged in a clean multi-panel collage layout: central key mood image of a foggy Nordic pine forest at dawn, three secondary environmental atmosphere panels showing frosted mossy rocks, calm mist over lake water, and minimal timber cabin architecture, a texture macro detail panel showing coarse dark wool fabric and weathered birch bark, and a five-color palette swatch bar at the bottom featuring hex colors #1A2B2C, #3F5E4D, #8C9A8B, #C2C8C5, #E5E8E6. Unified visual direction, coherent aesthetic tone, professional creative agency presentation board, high resolution, sharp focus. Moodboard concept: Nordic brutalism meets quiet mist solitude.
```

---

## 5. Object & Inventory Item Stock Sheet Template

Use this structure for e-commerce stock assets, isolated inventory items, collectibles, or UI icon reference sheets.

### Template Formula
```text
A professional inventory asset reference sheet showing a collection of matching items. Clean grid arrangement of [NUMBER] distinct objects: [OBJECT_LIST]. Each item rendered individually with subtle shadow, uniform scale, consistent lighting, and matching design language. Solid neutral off-white studio background, minimalist commercial product design presentation, high resolution, sharp focus, clean vector concept art style. Asset theme: [THEME_DESCRIPTION].
```

### Example Inventory Prompt
```text
A professional inventory asset reference sheet showing a collection of matching items. Clean grid arrangement of six distinct fantasy potion bottles: health elixir in red glass, mana potion in blue crystal, stamina tonic in yellow flask, poison antidote in green vial, invisibility potion in iridescent orb, and strength serum in dark bronze decanter. Each item rendered individually with subtle shadow, uniform scale, consistent lighting, and matching design language. Solid neutral off-white studio background, minimalist commercial product design presentation, high resolution, sharp focus, clean vector concept art style. Asset theme: Alchemy shop inventory asset pack.
```
