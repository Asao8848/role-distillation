# Anchor Generation Recipe

> How to (re)generate the 6 standard anchor images.
> Always record the run in `assets/anchors/v<N>/GENERATION.json`.

## Backend
- Provider: <user-chosen> (FAL recommended for photorealism)
- Model: <user-chosen> (FLUX.1-dev / SDXL suggested)
- Mode: T2I from `profile.yaml` fields, OR I2I using one anchor as seed

## Per-image prompts

### front_full.png
```
{profile.baseline} {profile.hair} {profile.features} {profile.default_outfit},
front view, full body, neutral background,
photography, 8k, sharp focus,
```
Negative: `cartoon, anime, deformed, extra fingers, blurry`

### front_45.png
```
... (same as above) + 45 degree angle, three-quarter view, half body
```

### side_90.png
```
... (same as above) + 90 degree side profile, full body
```

### back_full.png
```
... (same as above) + back view, hair detail visible
```

### face_closeup.png
```
... (focus on face) + closeup, head and shoulders, no body
```

### neck_closeup.png
```
... (focus on neck/clavicle) + closeup, signature marker visible
```

## Seed discipline
- All 6 anchors share the same `base_seed`
- This is what makes them look like the same person
- Record `base_seed` in GENERATION.json
- Vary per-image seed by ±100 only for minor pose variation

## GENERATION.json template

```json
{
  "version": "v1.0",
  "model": "<model-id>",
  "base_seed": 12345678,
  "negative_prompt": "...",
  "images": [
    {
      "file": "front_full.png",
      "seed": 12345678,
      "prompt": "...",
      "approved_at": "YYYY-MM-DD"
    }
  ]
}
```

## Quality bar

The user decides if an anchor is good enough. Don't ship anchors
the user hasn't eyeball-approved.

Test: **"Could a stranger recognize all 6 images as the same
person?"** — not photorealism, not beauty.

## When to re-run the full set
- Any change to `profile.yaml` baseline / hair / face shape fields
- Anchor drift detected by `scripts/diff-anchors.sh`
- User explicitly requests a refresh

Never patch one anchor in isolation. Always re-run all 6 with the
updated prompt + same base_seed.
