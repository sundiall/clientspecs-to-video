# Gemini Omni & Veo Video Prompting Reference Guide

This reference guide provides a director's cheat sheet for crafting prompts for Google's Gemini Omni and Veo video models. It incorporates Google DeepMind's official prompt guidelines (specifically focusing on **Action choreography**) along with validated visual directing techniques.

---

## 1. Model Architecture & Core Philosophy

Gemini Omni and Veo are visual-spatial reasoning models trained on multimodal understanding of physics, optics, geometry, and temporal dynamics.

### Key Conceptual Differences
1. **Intention-Driven Directing vs. Tag Soup**: Older image/video models relied on prescriptive keyword strings (e.g., `masterpiece, 8k, unreal engine, photorealistic`). Gemini Omni understands natural language prose and real-world concepts (e.g., *"cinematic 35mm film shot of a flooded street at dusk"*).
2. **Built-in Physical Awareness**: The model natively understands gravity, momentum, refraction, surface reflection, and fabric weight. Describe what happens physically rather than trying to explain how the AI should render it.
3. **Singularity of Action**: Keep primary motion clear and singular per 4–8 second generation window.
4. **Front-Loaded Weighting**: The first 15–20 words carry the highest impact on subject definition and framing.

---

## 2. DeepMind Action & Motion Choreography Guide (Tab 4: Action)

Action is the core driver of video generation stability. Follow these guidelines to achieve fluid, believable motion without structural distortion.

### A. Verb-First Sequential Action
Structure character and subject movement chronologically using action verbs:
- **Good**: *"A martial artist crouches low, sweeps his right leg across the floor, and stands up into a defensive posture."*
- **Bad**: *"A martial artist with sweeping legs and crouching stance standing defensively."*

### B. Physical Forces & Material Interactions
Explicitly name physical interactions to ground the action:
- **Fluid Dynamics**: *"splashes outward in droplets"*, *"ripples smoothly from the center"*, *"tide recedes leaving wet gleaming sand"*.
- **Cloth & Hair Physics**: *"silk scarf flutters violently in the gale"*, *"heavy woolen coat sways with each heavy step"*.
- **Particle & Environmental Mechanics**: *"dust motes drift through sunlight"*, *"sparks fly upward from the anvil"*, *"snowflakes melt as they hit the glass"*.

### C. Speed & Pacing Ramps
Control timing using motion speed descriptors:
- **Slow Motion**: *"in deliberate slow motion (60fps feel)"*, *"time slows as the drop falls"*.
- **Burst / High Energy**: *"suddenly darts forward"*, *"explodes into motion"*.
- **Smooth / Sustained**: *"glides effortlessly"*, *"moves in a steady, continuous progression"*.

---

## 3. Cinematography & Camera Matrix

### A. Framing & Shot Types

| Shot Type | Prompt Descriptor | Visual Impact | Recommended Lens |
| :--- | :--- | :--- | :--- |
| **Extreme Close-Up (ECU)** | `Tight macro shot focusing on...` | High emotional intensity, detail focus | 85mm–100mm Macro |
| **Close-Up (CU)** | `Close-up shot of the subject's face...` | Expressive character moments | 85mm f/1.8 |
| **Medium Close-Up (MCU)** | `Medium close-up shot from chest up...` | Dialogue, interview style, standard framing | 50mm f/2.0 |
| **Medium Shot (MS)** | `Medium shot showing waist up...` | Character interaction & body language | 35mm–50mm |
| **Wide / Establishing** | `Wide establishing shot of...` | Contextualizing environment & scope | 24mm–28mm |
| **Low-Angle Shot** | `Low-angle shot looking upward at...` | Conveys power, heroics, or scale | 24mm wide angle |
| **High-Angle / Overhead** | `High-angle bird's-eye view looking down...` | Vulnerability, tactical layout, map view | 35mm |

### B. Single-Vector Camera Movements

Choose **one primary camera trajectory** per shot:

- **Push-In (Dolly In)**: `Slow camera push-in toward the subject's eyes`
- **Pull-Out (Dolly Out)**: `Smooth camera pull-out revealing the surrounding crowd`
- **Orbit (360° / Arc Shot)**: `Slow 180-degree smooth orbit around the standing character`
- **Tracking / Follow Shot**: `Low tracking shot following the runner's feet from the side`
- **Crane / Pedestal Up**: `Crane shot moving smoothly upward from ground level to rooftop height`
- **Handheld Follow**: `Subtle handheld camera movement following behind the protagonist`
- **Static Shot**: `Static locked-off camera with zero movement, subject moves through frame`

> **Warning**: Avoid combining conflicting movements (e.g., *"zoom in while panning right, orbiting left, and dollying back"*). This causes video warping and jitter.

---

## 4. Lighting & Atmospheric Articulation

Lighting dictates depth, mood, and photo-realism. Specify source, quality, direction, and color temperature.

### A. Lighting Quality & Sources
- **Golden Hour / Warm**: `Golden hour sunlight streaming horizontally at 3200K, long soft shadows`
- **Diffused / Soft Window**: `Soft diffused natural daylight entering from a large side window`
- **Cinematic Key & Rim**: `High contrast key light from camera left with a cool 5600K rim light tracing the silhouette`
- **Neon / Cyberpunk**: `Vibrant cyan and magenta neon glow reflecting off wet asphalt`
- **Volumetric / Crepuscular**: `Volumetric god rays filtering through dense pine forest fog`

### B. Color Grading Palettes
- **Filmic Kodak Portra**: `Warm pastel tones, natural skin tones, soft grain`
- **Moody Noir / Desaturated**: `Desaturated cold blue color palette with deep crushed blacks`
- **Vivid Commercial**: `Crisp, high-saturation color palette with neutral white balance`

---

## 5. Audio & Soundscape Integration

Gemini Omni and Veo natively synthesize multi-channel audio synchronized with the visual performance.

### Audio Layer Structure
Always place audio instructions at the very end of your prompt using the `Audio:` prefix.

```text
Audio: [DIEGETIC ENVIRONMENT SFX], [NON-DIEGETIC MUSIC], dialogue in [TONE]: "[EXACT DIALOGUE]"
```

### Examples
- **Cinematic Scene**:
  `Audio: howling wind against window glass, low ominous brass orchestral note, dialogue in a whispered voice: "The storm is here."`
- **Action Sequence**:
  `Audio: heavy tires screeching on concrete, engine roaring, rhythmic pulse synth music.`
- **Nature / Calm**:
  `Audio: gentle stream trickling over stones, birds chirping in distance, soft acoustic guitar melody.`

---

## 6. Multi-Turn Conversational Editing

Gemini Omni supports iterative editing. Instead of starting from scratch when a video needs adjustment, issue a delta prompt modifying specific parameters.

### Editing Strategies

1. **Camera Modification**:
   - *Turn 1*: `"A warrior standing on a mountain peak at sunset."`
   - *Turn 2 (Edit)*: `"Change to a low-angle wide shot looking up at the warrior as wind blows his cloak."`

2. **Lighting / Atmosphere Shift**:
   - *Turn 1*: `"A coffee shop interior during daytime."`
   - *Turn 2 (Edit)*: `"Change the lighting to nighttime with warm ambient table lamps and rain dripping down the exterior window."`

3. **Action Refinement**:
   - *Turn 1*: `"A woman sitting at a desk."`
   - *Turn 2 (Edit)*: `"Have the woman open a glowing envelope, smile, and look up toward the camera."`

---

## 7. Reference Image Anchors (I2V & Consistency)

When passing reference images (up to 3 images) into Gemini Omni:

- **Image 1 (Character Anchor)**: Preserves character facial structure, hair, and costume.
- **Image 2 (Style / Color Anchor)**: Preserves color palette and lighting aesthetic.
- **Image 3 (Environment Anchor)**: Preserves background geography or product setting.

### Prompting with Reference Anchors
In your text prompt, reference the image subject explicitly:
```text
Starting from [Reference Image 1], the character turns her head toward camera left, smiles softly, and steps into the lit hallway. Maintain wardrobe and hair from Image 1 under the warm ambient lighting of Image 3.
```

---

## 8. Production Prompt Library

### Template 1: Cinematic Narrative Feature
> **Prompt**: Medium shot on a 50mm anamorphic lens of an aged clockmaker in a dusty 1920s workshop. He carefully inserts a tiny brass gear into a pocket watch with tweezers, holds his breath, and smiles as the watch begins ticking. Slow camera push-in toward his hands. Lit by warm 3000K desk lamp light from camera right, creating soft volumetric dust rays in the air. 35mm film aesthetic with subtle grain and rich shadows. Audio: ticking pocket watch, soft breathing, gentle piano score.

### Template 2: Luxury Product Commercial
> **Prompt**: Close-up macro shot of a sleek matte black perfume bottle resting on dark polished obsidian glass. A single drop of water lands on the bottle's shoulder and ripples outward in slow motion. Slow 180-degree orbit around the bottle. High contrast studio rim lighting highlighting the sharp metallic edges, cool 5600K color grade. Modern minimalist editorial aesthetic. Audio: soft water drop impact, deep atmospheric bass rise.

### Template 3: Stylized 3D Animation
> **Prompt**: Medium wide shot of a cute stylized 3D robot running along a cobblestone street in a fantasy steampunk city. The robot leaps over a puddle, land smoothly, and continues sprinting forward. Low-angle tracking shot moving alongside the robot. Vibrant color palette, soft global illumination, Pixar-style character shading. Audio: metallic footfalls clinking on cobblestones, whirring gears, upbeat orchestral adventure music.

### Template 4: Nature & Wildlife Documentary
> **Prompt**: Extreme close-up shot of a majestic snow leopard's eyes amidst a heavy blizzard in the Himalayas. The leopard blinks slowly as snowflakes drift across its fur. Static camera shot with shallow depth of field. Natural overcast daylight, cold blue color temperature. IMAX 70mm wildlife documentary style. Audio: howling mountain wind, crisp snow crunching in distance.
