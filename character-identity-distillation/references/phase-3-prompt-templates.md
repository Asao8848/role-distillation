# Phase 3 — Anchor image prompts — full templates

Long-form companion to SKILL.md's Phase 3 section. Each of the 6
standard anchor views gets a full prompt template here.

## Common prefix (paste from profile.yaml)

```
{baseline.height_cm}cm tall, {baseline.body_type}, {baseline.skin_tone} skin,
{baseline.face_shape} face,
{features.eyebrows} eyebrows, {features.eyes} eyes with {features.pupils} pupils,
{features.nose} nose, {features.lips} lips,
{hair.length_cm}cm {hair.color} {hair.texture} hair, {hair.part} part, bangs: {hair.bangs},
```

## Common suffix (every anchor)

```
photography, 8k, sharp focus, neutral background,
```

## Common negative prompt (every anchor)

```
cartoon, anime, deformed, extra fingers, blurry, watermark, text
```

## Per-view templates

### front_full.png — front view, full body

```
{common_prefix}
wearing {default_outfit.inner} under {default_outfit.top},
{default_outfit.bottom}, {default_outfit.legs}, {default_outfit.shoes},
jewelry: {default_outfit.jewelry},

front view, full body, standing straight, hands relaxed at sides,
{common_suffix}
```

### front_45.png — three-quarter view, half body (the "money shot")

```
{common_prefix}
wearing {default_outfit.inner} under {default_outfit.top},
{default_outfit.bottom}, {default_outfit.legs}, {default_outfit.shoes},
jewelry: {default_outfit.jewelry},

45 degree angle, three-quarter view, half body (waist up),
slight smile or neutral expression, looking at camera,
{common_suffix}
```

### side_90.png — 90° side profile, full body

```
{common_prefix}
wearing {default_outfit.inner} under {default_outfit.top},
{default_outfit.bottom}, {default_outfit.legs}, {default_outfit.shoes},
jewelry: {default_outfit.jewelry},

90 degree side profile, full body, head turned exactly to the side,
nose / jaw / ear shape clearly visible,
{common_suffix}
```

### back_full.png — back view (hair, posture)

```
{common_prefix}
wearing {default_outfit.inner} under {default_outfit.top},
{default_outfit.bottom}, {default_outfit.legs}, {default_outfit.shoes},
jewelry: {default_outfit.jewelry},

back view, full body, hair detail from behind clearly visible,
shoulder line and back posture visible,
{common_suffix}
```

### face_closeup.png — face detail (eyes, skin, makeup tier)

```
{common_prefix}
{default_outfit.jewelry},

closeup, head and shoulders only, no body,
eyes / skin / {makeup_gradient.L1_default} clearly visible,
{common_suffix}
```

### neck_closeup.png — neck / clavicle / signature marker

```
{common_prefix}
{default_outfit.jewelry},

closeup of neck and clavicle area, signature marker ({markers[0]}) visible,
hair pulled back or styled to expose neck,
{common_suffix}
```

## Seed discipline

- All 6 anchors use the **same `base_seed`**
- This is what makes them look like the same person
- Per-image seed can vary by ±100 for minor pose variation
- Record `base_seed` in `assets/anchors/v1.0/GENERATION.json`

```json
{
  "version": "v1.0",
  "model": "fal-flux/dev",
  "base_seed": 12345678,
  "negative_prompt": "cartoon, anime, deformed, extra fingers, blurry, watermark, text",
  "images": [
    { "file": "front_full.png",    "seed": 12345678, "prompt": "..." },
    { "file": "front_45.png",      "seed": 12345678, "prompt": "..." },
    { "file": "side_90.png",       "seed": 12345678, "prompt": "..." },
    { "file": "back_full.png",     "seed": 12345678, "prompt": "..." },
    { "file": "face_closeup.png",  "seed": 12345678, "prompt": "..." },
    { "file": "neck_closeup.png",  "seed": 12345678, "prompt": "..." }
  ]
}
```

## Drift detection

After all 6 are approved, record md5sums via:

```bash
bash scripts/diff-anchors.sh {HERMES_HOME}/skills/identity/<slug>
```

If you re-run the anchor set later (e.g. seed change, profile update),
the script will tell you which files drifted.

## When to re-run the full set (not just one anchor)

- Any change to `profile.yaml` baseline / hair / face shape
- Drift detected
- User explicitly requests a refresh

**Never patch one anchor in isolation.** Always re-run all 6 with
the updated prompt + same base_seed.
