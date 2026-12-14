# FLUX Text-to-Image Prompting Guide (Reference)

> A comprehensive reference guide for prompting the **FLUX** model family (FLUX.1, FLUX.1 Kontext, and FLUX.2), based on official Black Forest Labs (BFL) documentation.

---

## 1. Overview & Core Philosophy

### How FLUX Reads Prompts
FLUX works best with **natural language descriptions**. Rather than comma-separated lists of disjointed keywords ("masterpiece, 8k, trending on artstation"), FLUX interprets full sentences that describe scene elements, spatial relationships, lighting, and mood.

* **Clear & Descriptive**: Natural phrasing helps the model understand how elements interact in a scene.
* **Specific Detail > Keyword Filler**: Concrete details yield distinct visual results; vague quality hype words dilute the prompt.
* **Front-Loading Priority**: Important subjects, text, or primary stylistic directions should appear early in the prompt.
* **Multilingual Capabilities**: FLUX understands multiple languages natively (e.g., Japanese, Spanish, German, Thai, Arabic, Icelandic). However, English prompts provide the highest precision since the majority of training captions are in English.

---

## 2. Prompt Structure & Formula

While FLUX can generate images from simple descriptions, organizing your instructions using a structured framework gives you fine-grained control over the final output.

### The Universal Prompt Template

```text
[SUBJECT], [LOCATION], [STYLE], [CAMERA SETTINGS], [LIGHTING], [COLORS], [EFFECT], [ADDITIONAL ELEMENTS]
```

> **Note**: This template is a guiding structure, not a rigid formula. Keep prompts short when starting and add only the slots that actively improve your image.

---

### Component Breakdown

| Component | What It Controls | Example Phrases |
| :--- | :--- | :--- |
| **Image Type** | Framing category & primary format | `portrait`, `landscape`, `bird's-eye view`, `macro shot`, `abstract composition` |
| **Subject** | Main visual focus | `a young woman with curly red hair`, `a Siamese cat with a blue collar`, `a futuristic mechanical watch` |
| **Location / Setting** | Environmental context & backdrop | `in a bustling Tokyo alley`, `on a serene beach at sunset`, `inside a dimly lit jazz club` |
| **Style** | Artistic or visual medium | `fashion editorial photography`, `80s vintage photo`, `anime illustration`, `oil painting` |
| **Camera Settings** | Lens focal length, aperture, angle | `85mm lens`, `f/1.4 shallow depth of field`, `low-angle shot`, `35mm film` |
| **Lighting** | Light sources, direction & quality | `soft window light`, `golden hour sunlight`, `harsh direct flash`, `neon backlighting` |
| **Colors** | Primary color palette | `muted beige and forest green`, `neon purple and cyan`, `monochrome black and white` |
| **Effect** | Visual surface treatment | `subtle film grain`, `soft bloom`, `motion blur`, `bokeh`, `double exposure` |
| **Additional Elements** | Atmospheric details | `wind-blown hair`, `falling autumn leaves`, `glowing reflections on wet pavement` |

---

### Step-by-Step Prompt Expansion

Start simple and refine iteratively:

1. **Step 1 — Subject & Type**:
   > `portrait, a young woman with curly red hair`
2. **Step 2 — Add Location**:
   > `portrait, a young woman with curly red hair, in a bustling city street`
3. **Step 3 — Add Visual Direction & Lighting**:
   > `portrait, a young woman with curly red hair, in a bustling city street, fashion editorial photography, 85mm lens, soft golden hour light`
4. **Step 4 — Refine with Color, Effects & Details**:
   > `portrait, a young woman with curly red hair, in a bustling city street, fashion editorial photography, 85mm lens, soft golden hour light, warm amber and charcoal tones, subtle film grain, wind-blown hair and blurred city lights`

---

## 3. Typography & Text Rendering

FLUX features advanced text-rendering capabilities. Follow this 3-step workflow to generate clean, legible text within images.

### The 3-Step Text Workflow

1. **Enclose Text in Quotation Marks**: Use double quotes around exact text strings (e.g., `"COFFEE SHOP"`, `"Est. 1952"`).
2. **Specify Placement & Medium**: Tell the model where and how the text appears (e.g., *"The text 'OPEN' appears in red neon letters above the entrance"*).
3. **Define Font Style & Typography**: Describe font personality (e.g., *"bold serif typography"*, *"industrial sans-serif lettering"*, *"3D chrome text"*).

---

### Precision Text Features

* **HEX Color Codes**: Specify exact brand colors for text or objects:
  > `The logo text "NEXUS" in color #FF5733 printed on a matte black cylinder`
* **Front-Load Text Instructions**: Place critical text descriptions near the beginning of your prompt for higher rendering accuracy.
* **Keep Text Concise**: Shorter words and phrases render with significantly higher reliability than long sentences.

### Typography Styles Reference

| Style | Description & Usage | Example Phrase |
| :--- | :--- | :--- |
| **3D Text** | Dimensional, metallic, or tactile lettering | `"raised chrome 3D letters with realistic metal reflections"` |
| **Neon Signage** | Atmospheric glowing tube lighting | `"glowing red neon sign spelling 'OPEN' against a dark brick wall"` |
| **Vintage / Weathered** | Chipped, rusted, or aged signage | `"weathered painted sign with chipped paint reading 'MOTEL'"` |
| **Environmental** | Carved, etched, or woven into surroundings | `"carved directly into the ancient mossy stone wall reading 'SANCTUARY'"` |
| **Product / Packaging** | Printed text on labels, magazines, posters | `"bold headline 'SPRING EDITION' across the top of a magazine cover"` |

---

## 4. Style, Aesthetics & Camera Simulation

### Photorealism & Gear Simulation

For authentic photographic outputs, reference real-world camera gear, lens focal lengths, apertures, and film stocks:

* **Modern Digital**: `"shot on Sony A7IV, 85mm f/1.4 lens, clean sharp focus, high dynamic range"`
* **Medium Format Studio**: `"shot on Hasselblad X2D, 80mm lens, f/2.8, natural softbox studio lighting"`
* **Analog Film**: `"shot on 35mm Kodak Portra 400, natural film grain, warm organic colors, shallow depth of field"`
* **2000s Digicam Aesthetic**: `"early digital camera style, 2000s digicam look, harsh flash photography, slight noise, candid"`
* **80s Vintage**: `"80s vintage photo, warm color cast, soft focus, heavy film grain, retro snapshot"`

---

### Art Forms & Mediums

FLUX generates high-fidelity non-photographic artwork when prompted with specific medium descriptions:

* **Painting**: `oil painting`, `impasto brushstrokes`, `watercolor wash`, `impressionist style`, `fauvism`
* **Illustration**: `pencil sketch`, `charcoal drawing`, `cel-shaded anime style`, `vector graphic`, `flat poster design`
* **Digital Art**: `lo-fi digital art`, `concept art matte painting`, `3D stylized render`
* **Specialty Art**: `sculpture`, `papercraft collage`, `lithography`, `ceramic art`, `textile art`

### Style Fusion & Aesthetics Annotations

* **Style Fusion**: Combine contrasting concepts with a unifying color palette:
  > *"Ancient Greek marble statue precision fused with cyberpunk neon lighting, holographic overlays, electric blue and magenta glow."*
* **Style & Mood Tagging**: Append explicit style/mood markers at the end of prompts for consistent aesthetic steering:
  > `[Scene Description]. Style: Country chic meets luxury editorial. Mood: Serene, romantic, grounded.`

---

## 5. Lighting & Composition

Lighting is the single most influential factor in determining image depth, realism, and emotional tone.

### Describing Light Like a Photographer

Always specify light across five parameters:
1. **Source**: Natural (sun, window), Artificial (neon, spotlight), Ambient, Practical (lamps, fire).
2. **Quality**: Soft, diffused, harsh, direct, specular.
3. **Direction**: Side light (key at 90°), Backlight / Rim light, Overhead, Front fill.
4. **Temperature / Color**: Warm golden, cool twilight, neutral studio daylight, colored neon.
5. **Interaction**: Rays piercing mist, reflections on wet asphalt, soft shadows.

---

### Lighting Styles

| Lighting Type | Description | Best Used For |
| :--- | :--- | :--- |
| **Golden Hour** | Warm, soft, low-angle sunlight | Landscapes, romantic portraits, outdoor editorial |
| **Blue Hour** | Cool, moody twilight light | Urban street scenes, reflective wet pavement, quiet scenes |
| **Rembrandt Lighting** | Key light at 45° creating a small light triangle on shadow cheek | Dramatic portraiture, moody character studies |
| **Split Lighting** | Key light at 90° illuminating exactly half the face | High-contrast drama, mysterious portraits |
| **Chiaroscuro** | Extreme contrast between deep shadows and bright highlights | Film noir, dramatic oil painting aesthetics |
| **Practical Lighting** | Visible in-scene light sources (lamps, candles, neon signs) | Environmental realism, cyberpunk streetscapes |
| **Overcast / Diffused** | Soft, shadowless wrap-around light | Product photography, clean macro details |

---

## 6. Working Without Negative Prompts

Most FLUX models do not support negative prompts. Furthermore, diffusion models struggle with linguistic negation (e.g., prompting *"a street with no cars"* prompts the model to generate cars).

### The Positive Replacement Strategy

Instead of describing what **not** to include, describe the **positive state** that replaces it.

#### The 3-Step Mental Process
1. **Identify** the unwanted element: *"no people"*
2. **Ask**: *"What exists in that space instead?"*
3. **Describe** the positive replacement: *"peaceful solitary pathway"*, *"deserted cobblestone street"*

---

### Negative to Positive Replacement Reference

| Unwanted Negation | Positive Replacement Phrase |
| :--- | :--- |
| `"no people" / "no crowds"` | `"empty", "deserted", "solitary", "secluded"` |
| `"no clothes"` | `"bare skin", "natural form"` |
| `"no colors"` | `"monochrome", "black and white", "grayscale", "desaturated"` |
| `"no text / no logo"` | `"clean unmarked surface", "blank slate", "unbranded"` |
| `"no modern elements"` | `"period-accurate", "traditional historical architecture"` |
| `"not dark"` | `"brightly lit", "sun-drenched", "flooded with morning light"` |
| `"not sad"` | `"joyful", "serene", "beaming smile"` |
| `"no cars"` | `"pedestrian walkway", "cobblestone foot path"` |
| `"portrait with no background clutter"` | `"portrait against a smooth minimalist gradient background"` |

---

## 7. Technical Parameters & Model Quick Reference

### Aspect Ratios & Framing Intent

Match the aspect ratio parameter to the visual intent to prevent awkward cropping:

| Ratio | Format | Primary Use Case |
| :--- | :--- | :--- |
| **1:1** | Square | Social media posts, profile pictures, isolated product shots |
| **16:9** | Landscape Widescreen | Web banners, hero imagery, cinematic concepts, presentations |
| **9:16** | Vertical Portrait | Mobile screens, story formats, full-body vertical fashion |
| **4:3** | Standard Photo | Traditional photography framing, medium shots |
| **3:2** | DSLR Standard | Classic 35mm film and digital SLR landscape/portrait orientation |
| **21:9** | Ultra-Widescreen | Panoramic landscapes, cinematic film stills |

---

### Model-Specific Capabilities Cheat Sheet

#### FLUX.2 [pro] & [max]
* **Prompt Length**: Supports up to **32K tokens**.
* **Negative Prompts**: Not supported — use positive replacement framing.
* **Typography**: Industry-leading text accuracy — use quotation marks (`"TEXT"`).
* **HEX Color Matching**: Fully supports exact color values (e.g., `"in color #4A90E2"`).
* **Prompt Upsampling**: Automatically enriches short prompts with contextual detail while preserving intent.

#### FLUX.2 [klein]
* **Literal Prompt Following**: "What you write is what you get" — does not upsample short prompts automatically.
* **Writing Style**: Use descriptive prose and full sentences rather than comma-separated tag lists.
* **Lighting Focus**: Responds heavily to lighting parameters; detailed light descriptions drastically improve quality.

#### FLUX.1 Kontext
* **Image-to-Image & Reference Workflows**: Accepts image inputs alongside text prompts.
* **Editing Principle**: Describe what should **change** relative to the reference image; the input image maintains base context.
* **Text Editing**: Enclose replacement text in quotes (e.g., `Replace 'joy' with 'BFL'`).
* **Preservation Directives**: Explicitly state elements to retain (e.g., *"while maintaining the same face and hairstyle"*).

---

## 8. Master Reference Cheat Sheets

### Camera & Focal Length Cheat Sheet

| Parameter | Value | Visual Outcome |
| :--- | :--- | :--- |
| **Aperture** | `f/1.4 – f/2.8` | Shallow depth of field, heavily blurred background (bokeh) |
| **Aperture** | `f/8 – f/16` | Deep depth of field, sharp foreground-to-background focus |
| **Focal Length** | `24mm` | Wide-angle, immersive perspective, environment emphasis |
| **Focal Length** | `35mm` | Natural documentary feel, balanced subject & setting |
| **Focal Length** | `50mm` | Eye-level neutral perspective, zero lens distortion |
| **Focal Length** | `85mm` | Flattering portrait length, background compression |
| **Focal Length** | `135mm+` | Telephoto lens, extreme subject isolation & background zoom |
| **ISO** | `ISO 100` | Pristine image, zero grain |
| **ISO** | `ISO 1600–3200` | Atmospheric grain and film noise |

---

### Composition Techniques

| Technique | Description & Example Phrase |
| :--- | :--- |
| **Rule of Thirds** | `"subject placed along the right third grid line, natural balanced framing"` |
| **Leading Lines** | `"cobblestone street lines converging toward the central doorway"` |
| **Foreground Layering** | `"out-of-focus wet leaves in the immediate foreground framing the subject"` |
| **Worm's Eye (Low Angle)** | `"extreme low-angle shot looking up, making the structure look imposing"` |
| **Bird's Eye (Top-Down)** | `"flat-lay top-down bird's-eye view, geometric arrangement on wooden table"` |
| **Symmetrical Balance** | `"perfectly centered symmetrical framing down an architectural hallway"` |
| **Negative Space** | `"minimalist composition with vast negative space on the left"` |
