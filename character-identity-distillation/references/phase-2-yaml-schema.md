# Phase 2 — YAML + Schema (profile.yaml, schema.yaml) — authoring guide

Long-form companion to SKILL.md's Phase 2 section.

## Why this phase exists

Phase 1 (profile.md) is human-readable. The agent can read it. But:

- Other skills need to programmatically pull "give me the height" or
  "is bangs true or false" — markdown is hard to parse reliably
- Versioning needs structure — markdown diffs are noisy
- Validation needs a schema — "did the user fill in everything they
  should have?"

Phase 2 solves all three.

## profile.yaml — full field reference

```yaml
version: 0.2.0               # semver
last_updated: 2026-06-12
status: draft                # draft | locked
frozen_at: null              # ISO timestamp when status -> locked

baseline:
  height_cm: 165             # integer, 140-200
  weight_kg: 49              # integer or one-decimal, 35-120
  measurements: { bust: 82, waist: 58, hip: 86 }
  shoe_size: 37              # integer
  body_type: "narrow-shoulder, long-neck, slim"
  skin_tone: "cool-white, cream, no visible flaws"
  face_shape: "oval-elongated, V-jaw, mid-low cheekbone"

hair:
  length_cm: 50
  color: "pure black"
  texture: "straight with slight wave"
  bangs: false
  part: "mid or 4-6"

features:
  eyebrows: "wild straight, no defined arch"
  eyes: "narrow almond, inner-fold, slightly upturned outer corner"
  pupils: "dark brown near black"
  nose: "small straight, medium bridge, round tip"
  lips: "petal, plump lower, nude-pink"

markers:
  - { type: "mole", location: "right clavicle 2cm below", color: "light" }
  - { type: "choker", location: "neck", color: "black" }   # optional second

makeup_gradient:
  L0_skin: "lip balm only"
  L1_default: "thin base, nude lip, fine liner"
  L2_full: "contour, red lip, false lashes"
  L3_extreme: "smoky, heavy contour"

default_outfit:
  inner: "black lace bustier"
  top: "white fitted shirt, top 2 buttons open"
  bottom: "black pencil skirt, 8cm above knee"
  legs: "black 20D stockings"
  shoes: "black pointed stiletto, 8cm heel"
  jewelry:
    - "silver stud earring"
    - "black leather choker, 1cm wide, silver O-ring"

seasonal:
  spring_summer: "shirt color rotation, optional bare legs"
  autumn_winter: "wool short coat, 80D stockings"

owner_tunable:                # expanded in Phase 4
  tiers: [A_formal, B_default, C_home, D_extreme]
```

## schema.yaml — minimal but extensible

```yaml
required:
  - baseline.height_cm
  - baseline.weight_kg
  - baseline.skin_tone
  - baseline.face_shape
  - hair.color
  - features.eyes
  - features.nose
  - features.lips
  - markers
  - makeup_gradient.L1_default
  - default_outfit.top
  - default_outfit.bottom
  - default_outfit.shoes
  - default_outfit.jewelry

types:
  baseline.height_cm: number
  baseline.weight_kg: number
  baseline.measurements: object
  hair.bangs: boolean
  markers: array
  default_outfit.jewelry: array

ranges:
  baseline.height_cm: [140, 200]
  baseline.weight_kg: [35, 120]
  baseline.measurements.bust: [60, 120]
  baseline.measurements.waist: [45, 100]
  baseline.measurements.hip: [60, 130]
  hair.length_cm: [0, 200]
  shoe_size: [30, 50]

invariants:
  - "markers.length >= 1"
  - "default_outfit.jewelry.length >= 1"
  - "all status in ['draft', 'locked']"
  - "frozen_at is not null if status == 'locked'"
```

## Versioning discipline

| Bump | When |
|---|---|
| 0.0.x | Typo fixes that don't change the character |
| 0.x.0 | New section, new field, or major change to existing field |
| 1.0.0 | **Lock** — set `status: locked`, set `frozen_at`, no more 0.x |
| 1.x.0 | Post-lock improvements — require explicit user unlock to do |

When you bump 1.x.0, you must also:

1. Note in CHANGELOG.md that this is a post-lock change
2. Re-run Phase 3 anchors if baseline / hair / face fields changed
3. Bump the anchor version directory (`v1.0` → `v1.1`)

## Validation script

Run before every commit (or any time the user asks "is the profile
valid?"):

```bash
python scripts/validate-profile.py {HERMES_HOME}/skills/identity/<slug>
```

Returns:

- 0 = all checks pass
- 1 = schema missing
- 2 = required field missing
- 3 = type mismatch
- 4 = range violation
- 5 = invariant violation

The script is intentionally tiny (~150 LoC, stdlib + PyYAML) so it
can be tweaked per-character without ceremony.
