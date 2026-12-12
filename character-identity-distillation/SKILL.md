---
name: character-identity-distillation
description: Distill a real person (or fictional character) into a multi-layer, versioned identity system that any agent skill can reference for consistent appearance, voice, and behavior. Use when the user wants to "build a character profile", "make a persistent character", "lock in a persona's look across sessions", "set up an identity asset library", or asks for tiered/scene-based character descriptions. Covers the full 4-phase pipeline — text → structured → visual anchors → tunable profile + selective visuals — and the pitfalls of guessing numbers without visual input.
version: 1.1.0
author: 老板
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [identity, character, persona, distillation, profile, visual-anchor, tier, scene, plan]
    related: [hermes-persona, plan]
  changelog:
    - 1.1.0 (2026-08-15): 新增 P23(4-pane 横图锚出竖画布必然压扁身材)+ P24(身份锚点位置必须用绝对坐标 viewer's right 不用解剖坐标)+ P25(主人渐进式四字反馈节奏);worked example (example-project case study) 升 v1.0 → v2.0,描述 v1.0 → v4.0/v5.0 渐进锚基线迭代(v3 单张过 → v4 单张过 → v5 4-pane 过);新增 references/anchor-iteration-2026-08-15.md 增量落档完整 v1→v5 迭代细节
    - 1.0.0 (2026-07-21): 初版
---

# Character Identity Distillation

## Quick start (先看这里)

- **只有空模板** → `templates/`，复制出来填。
- **想看填完长什么样** → `examples/example-character/`（虚构角色「周听澜」，
  四阶段全跑完，`profile.yaml` 已 `locked`，校验输出 `OK`）。
- **只想要校验** → `python scripts/validate-profile.py <目录>`，输出 `OK` 即通过。

方法论正文在下面的 4-phase pipeline；踩坑记录与案例在 `references/`。

## ⚠️ DSH environment note (migrated 2026-10-14 into DeepSeek Harness)

This copy is a **byte-for-byte copy** of `~/.hermes/skills/identity/character-identity-distillation/` — the body was **not** rewritten. Two things to know when reading it inside DSH:

- **Tool names.** The body says `read_file` — in DSH the file-read tool is **`read`** (shell tool is `pwsh`; there is no `execute_code`, and no `skill_view` → use `skill`). The methodology itself is harness-neutral.
- **`{HERMES_HOME}` paths are historical.** They appear only in the *example-project case study* and pitfall examples (§`P19`, §`P21`, and the case-study prompt log) as records of where that work happened. They do **not** exist under DSH and are **not** meant to be resolved. The distilled character assets (profile + persona layers) live in a separate workspace and are **not** included in this skill.

Everything else — the 4-phase pipeline, the 25 collected pitfalls, the anchor/seed discipline, the tier & scene patterns — applies as written.

---

Design, build, and maintain a **multi-layer identity system** for a
character that an agent can reference across sessions, generate
consistent images of, and adapt to different scenarios without losing
who the character is.

The user maintains the system; the agent **reads from it on demand**
rather than re-deriving identity from prompt context. This is the
difference between "an agent that *is* the character" and "an agent that
*recalls a file* about the character".

---

## Critical pitfall (read this first)

**Never guess numbers for a character.** If the user asks you to build
a character profile, the first question is **"do you have a reference
person / reference photos?"** — not "what should they look like?".

A character distilled from a real reference person (1-5 high-quality
photos) has:

- Quantifiable features (脸型 V 型, 眉型 平直, etc.) traceable to
  visual evidence
- A "signature detail" that anchors identity (痣, choker, scar,
  hairstyle asymmetry) — easy to verify, easy to reproduce in
  generated images
- Defensible confidence when generating anchors or scene renders

A character built by the agent inventing numbers (165 cm / 49 kg /
"温柔的眼神") has none of these. The user's first reaction to the
second approach is almost always: *"Phase A 应当通过视觉识别我需要
蒸馏人物的照片才对"*. Don't be the agent that gets corrected on this
in turn 3.

**If the user wants to build a character but provides no reference,
ask before proceeding.** Options:

- (a) Provide 1-5 reference photos
- (b) Describe in extreme prose detail (works for some artistic
  characters, fails for photo-realism)
- (c) Use a published character (with image rights considered)
- (d) Defer character building until a reference exists

---

## The 4-phase pipeline

```
                 ┌──────────────────────────────────────┐
                 │  Real person + 1-5 reference photos   │
                 │  (user-provided)                      │
                 └──────────────┬───────────────────────┘
                                ↓
   ┌────────────────────────────────────────────────────────┐
   │  Phase 1 — Text profile                                │
   │  Input:  photos                                        │
   │  Tool:   vision_analyze (extract) + manual review      │
   │  Output: profile.md (10 sections, all numbers)         │
   └────────────────────────┬───────────────────────────────┘
                            ↓
   ┌────────────────────────────────────────────────────────┐
   │  Phase 2 — Structured profile                          │
   │  Input:  profile.md                                    │
   │  Tool:   manual field split + version bump             │
   │  Output: profile.yaml + schema.yaml + CHANGELOG.md     │
   └────────────────────────┬───────────────────────────────┘
                            ↓
   ┌────────────────────────────────────────────────────────┐
   │  Phase 3 — Visual anchors (image-to-image)             │
   │  Input:  profile.yaml + base seed                      │
   │  Tool:   image_generate with I2I (or T2I from YAML)    │
   │  Output: assets/anchors/v1.0/{front,side,back,...}.png │
   │          GENERATION.md (reproduction recipe)           │
   └────────────────────────┬───────────────────────────────┘
                            ↓
   ┌────────────────────────────────────────────────────────┐
   │  Phase 4 — Tunable profile + selective visuals         │
   │  Input:  anchors + YAML                                │
   │  Output: tiers.md (A/B/C/D)                            │
   │          scenes/*.md (scene scripts)                  │
   │          assets/tier-previews/ (on demand)             │
   │          assets/scene-renders/ (on demand)             │
   │          index.md (entry point for other skills)       │
   └────────────────────────────────────────────────────────┘
```

Each phase is **independent and re-runnable**. If Phase 3 anchors
drift, redo Phase 3 with the same seed + updated YAML — Phase 1-2
don't need to change. If a tier is wrong, edit `tiers.md` only.

---

## File layout (target end-state)

The character-distillation project is split across two locations —
the **character skill** holds the *kernel* (reusable identity /
behavior), the **project directory** holds all *project data* (per-
project artifacts). Do not put project data in the skill, do not
put skill rules in the project.

```
skills/identity/<character-slug>/                # KERNEL — reusable across projects
├── SKILL.md                                    # Identity + behavior + mechanisms
└── (NO profile.md / NO anchors / NO scenes)

projects/<character-slug>-distillation/         # PROJECT — per-character artifacts
├── README.md                                   # Project entry point
├── OVERVIEW.md                                 # Status / decisions / risk register
├── profile.md                                  # Phase 1 — text narrative
├── profile.yaml                                # Phase 2 — structured (single source of truth)
├── schema.yaml                                 # Phase 2 — field validation schema
├── CHANGELOG.md                                # Phase 2 — version log
├── GENERATION.md                               # Phase 3 — image-gen recipe
├── tiers.md                                    # Phase 4 — A/B/C/D definitions
├── index.md                                    # Phase 4 — entry point for other skills
├── scenes/                                     # Phase 4 — scene scripts
│   ├── README.md
│   ├── client-meeting.md                       # or domain-appropriate names
│   ├── ...
│   └── emergency.md
├── plans/                                      # Detailed implementation plans
│   └── <timestamp>-<character-slug>.md
└── assets/
    ├── anchors/v1.0/                           # Phase 3 — locked anchors
    │   ├── front_full.png
    │   ├── front_45.png
    │   ├── side_90.png
    │   ├── back_full.png
    │   ├── face_closeup.png
    │   ├── neck_closeup.png
    │   └── GENERATION.json
    ├── tier-previews/                          # Phase 4 — A/B/C/D preview images
    │   ├── A_formal.png
    │   ├── B_default.png
    │   ├── C_home.png
    │   └── GENERATION.json
    └── scene-renders/                          # Phase 4 — on-demand scene images
        ├── client-meeting.png
        └── GENERATION.json
```

**Why split?** The character skill is the agent's *kernel* — who the
character IS, how they BEHAVE, what MECHANISMS govern them. This is
reusable: the same `example-project` kernel might back multiple projects
(distillation project, daily-standup roleplay project, NSFW context
project). The project directory holds *artifacts specific to one
project* — the distilled profile, anchors, scenes. Putting them in
the skill directory mixes "who she is" with "what we built this
month", makes the skill undiffable, and breaks the rule that bundled
skill content is stable. See Pitfall P13.

---

## Phase 1 — Text profile (`profile.md`)

**Goal:** Convert reference photos into a 10-section narrative that
captures everything visible.

**Workflow:**

1. **User provides 1-5 photos** (multi-angle > multi-person)
2. **User explicitly names who the reference is** ("this is X" or
   "build a character inspired by X"). The agent must NOT guess.
3. **`vision_analyze`** on each photo with a structured extraction
   prompt covering: face shape, features, skin, hair, body, pose,
   makeup tier, attire, lighting, mood keywords, signature details
4. **Cross-photo dedup** — if the same mole appears in two photos,
   that's the signature detail
5. **Author `profile.md`** with the 10 sections below

**Required sections** (`profile.md`):

1. 基础体征 Baseline (height / weight / measurements / shoe / body
   type / skin / face shape / hair / brows / eyes / pupils / nose /
   lips / signature markers)
2. 妆容梯度 Makeup Gradient (L0-L3 with trigger conditions)
3. 默认着装 Default Outfit (inner / top / bottom / legs / shoes /
   jewelry)
4. 季节变体 Seasonal Variants
5. 主人可调档 Owner-Tunable Tiers (placeholder for Phase 4)
6. 气质关键词 Style Keywords (3-7 words)
7. 主人已确认 / 待确认 (version control)
8. 职责边界 Out of scope (what does NOT belong here)
9. 引用约定 Citation rules (single source of truth)
10. (Optional) 隐私边界 Privacy boundaries (what data must not be
    stored)

**Hard rules:**

- Numbers: ranges or exact values. No "大约" / "可能".
- Adjectives: must be externally verifiable. No "很美", "温柔".
- Signature marker: at least one. (痣 / 耳饰 / 疤痕 / 纹身 / 衣饰)
- **Photos themselves are NEVER stored in this skill directory.**
  Only text descriptions persist. If the user says "阅后即焚", honor
  it absolutely — no `![](path)` references to source images.
- If a section is genuinely unknown, mark as `待确认` and list in §7
  — do not invent.

**Single source of truth rule:** the YAML version (Phase 2) is the
authoritative version. `profile.md` is human-readable narrative that
mirrors the YAML. The two MUST agree; conflict → trust the YAML, fix
the MD.

---

## Phase 2 — Structured profile (`profile.yaml` + schema + CHANGELOG)

**Goal:** Make the profile machine-readable and versioned.

**When to do this:** when the user wants to generate images, share the
character with other skills, or has revisions to track.

**`profile.yaml` structure** (key fields — adapt to your character):

```yaml
version: 0.2.0               # semver, bump on any change
last_updated: 2026-06-12
status: draft                # draft | locked
frozen_at: null              # timestamp when status -> locked

baseline:
  height_cm: 165
  weight_kg: 49
  measurements: { bust: 82, waist: 58, hip: 86 }
  shoe_size: 37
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

**`schema.yaml`** defines required/optional/type for each field. Run
a simple YAML validation against this before every commit (or
whenever the user asks for a sanity check).

**`CHANGELOG.md`** follows Keep-a-Changelog format. Bump:

- `0.x.0` — adding new section or major field
- `0.x.y` — fixing a number, refining description
- `1.0.0` — locking the character (status: locked, frozen_at set)
- `1.x.0` — post-lock improvements (require explicit user unlock)

**Versioning discipline:** don't bump version for typo fixes that
don't change the character's appearance. Do bump for any number
change, any field rename, any tier/scene addition.

---

## Phase 3 — Visual anchors (`assets/anchors/v1.0/`)

**Goal:** Generate a small set of "anchor images" that lock the
character's appearance. Future image generation uses these as
reference inputs (I2I) to keep the character looking like themselves.

**Standard anchor set (6 images):**

| File | Purpose |
|---|---|
| `front_full.png` | Full body, front view, neutral pose |
| `front_45.png` | Three-quarter view, half body (the "money shot" for reference) |
| `side_90.png` | Profile, full body (locks nose / jaw / ear shape) |
| `back_full.png` | Back view (locks hair from behind, body posture) |
| `face_closeup.png` | Face detail (locks eyes / skin / makeup tier) |
| `neck_closeup.png` | Neck / clavicle detail (locks signature marker) |

**Generation recipe (record to `GENERATION.md`):**

```markdown
# Anchor Generation Recipe

## Backend
- Provider: FAL (or user's chosen image gen)
- Model: <user-chosen> (recommended: FLUX.1-dev or SDXL for
  photorealism)
- Mode: T2I from profile.yaml fields, or I2I with one anchor as seed

## Per-image prompts
- Each anchor has its own prompt template
- Common prefix: features from profile.yaml baseline
- Common suffix: "8k, sharp focus, photography, neutral background"
- Common negative: "cartoon, anime, deformed, extra fingers, blurry"

## Seed discipline
- All 6 anchors share the same `base_seed`
- This is what makes them look like the same person
- Record `base_seed` in GENERATION.json
- Vary per-image seed by ±100 only for minor pose variation
```

**`GENERATION.json` per batch:**

```json
{
  "version": "v1.0",
  "model": "fal-flux/dev",
  "base_seed": 12345678,
  "negative_prompt": "...",
  "images": [
    {
      "file": "front_full.png",
      "seed": 12345678,
      "prompt": "...",
      "approved_at": "2026-06-12"
    }
  ]
}
```

**Quality bar:** the user (not the agent) decides if an anchor is
"good enough". Don't ship anchors the user hasn't eyeball-approved.
The bar is: **"could a stranger recognize all 6 images as the same
person?"** — not photorealism, not beauty.

**Pitfall — anchor drift:** if the user rejects an anchor and asks
for a regen with a different prompt, the new image may not match the
other 5. The fix is always to re-run the FULL set with the updated
prompt + same base_seed. Never patch one anchor in isolation.

---

## Phase 4 — Tunable profile + selective visuals

**Goal:** Turn "the character has one look" into "the character has
N looks, pick the right one per context, and you can see each one".

**Tiers (A/B/C/D — keep the count small):**

| Tier | Name | Use case | When to use |
|---|---|---|---|
| A | Formal | Important meetings, first impressions | User says "见客户 / 正式场合" |
| B | Semi-formal / Default | Daily office, default standby | Default if no tier specified |
| C | Home | In-home, evening with user | User says "在家 / 今晚" |
| D | Extreme | User-explicit, never agent-initiated | User explicitly says so |

Each tier file specifies the FULL configuration — do not fragment
across multiple files. Scenes inherit tiers, then override with
`Scene-specific Adjustments`.

**Scenes:** each scene file names the tier it inherits, then lists
delta items (props, expression baseline, lighting, language quirks).
Scenes count should stay < 10; if you need more, combine into a
generic `emergency.md` and treat the rest as variants.

**`tiers.md` writing pattern:**

```markdown
# Tiers — 档位定义

## Tier A — Formal
### Use cases
- Important meeting / pitch / signing / first meeting

### Full config
- top: black fitted blazer + white shirt (all buttons)
- bottom: black high-waist trousers (9/10 length)
- ...
- makeup: L2 full
- hair: low bun or ponytail (exposing neck)
- optional: rimless glasses

## Tier B — Semi-formal / Default
### Full config
- (reference profile.yaml default_outfit)
- makeup: L1
- hair: loose, mid-part

## Tier C — Home
### Full config
- top: silk robe (deep wine / ink green, tie-front)
- ...
- makeup: L0
- jewelry: none

## Tier D — Extreme
### Use cases
- User explicit (rare, agent does not suggest)

### Full config
- (all fields user-specified, agent does not pre-fill)
- constraint: must be user-initiated; agent never auto-switches
```

**`scenes/<name>.md` writing pattern:**

```markdown
# Scene: <Name>

## Tier Reference
Inherit tiers.md Tier <X>

## Scene-specific Adjustments
### Key props
- ...
### Expression baseline
- ...
### Lighting
- ...
### Language quirks (this scene)
- ...

## Activation triggers
- User says "..."
- User says "..."
```

**Visual previews (`assets/tier-previews/`):** one image per tier,
generated from the anchor (Phase 3) + tier config. These are
**on-demand** — only generate when the user says "让奴婢看看" / "show
me X tier". Default: don't generate, don't inject.

**Scene renders (`assets/scene-renders/`):** one image per scene,
generated similarly. Same on-demand rule.

**`index.md`** is the entry point for OTHER skills. It must contain a
table mapping "what does the agent want to know" → "which file to
read". Example:

```markdown
# <Character> Identity — Index

| Question | File to read |
|---|---|
| What does the character look like? | profile.md / profile.yaml |
| What's tier X? | tiers.md |
| How does the character behave in scene Y? | scenes/Y.md |
| Show me tier X visually | assets/tier-previews/X.png |
| When was the character last changed? | CHANGELOG.md |
| How do I re-generate an image? | GENERATION.md |
```

---

## Design principles (apply throughout)

1. **Zero default injection.** Files in `tiers.md`, `scenes/*`,
   `assets/tier-previews/`, `assets/scene-renders/` do NOT load
   automatically. The agent reads them on demand based on context.
2. **Token economy.** Single file < 1 KB; scene count < 10; tier
   count = 4 (or less). Larger = wrong abstraction.
3. **DRY.** Scene files must reference tiers, not re-define. Anything
   in `tiers.md` is forbidden in `scenes/*.md` unless explicitly
   labeled `Scene-specific override`.
4. **Evolvable.** Scene files are independently addable/removable.
   Tier changes ripple to all scenes; that's the point.
5. **Visuals on demand.** Anchor images load only when the user asks.
   Tier previews and scene renders are generated only when the user
   asks. Default: never load visuals.
6. **Single source of truth.** `profile.yaml` > `profile.md` > agent
   memory. Conflicts: trust YAML, fix the others.
7. **No photographs of the reference person in the skill directory.**
   Text descriptions only. This is non-negotiable for privacy and
   also keeps the directory diff-friendly.

---

## Pitfalls (collected)

### P1 — Guessing numbers without visual input
**Symptom:** Agent invents "165 cm / 49 kg / V-jaw / wild straight
brows" without ever seeing a reference.
**User reaction:** *"Phase A 应当通过视觉识别我需要蒸馏人物的照片
才对"* (or stronger).
**Fix:** Always ask for reference photos first. If user wants to skip
photos, mark every numeric field `待确认` and do not let downstream
phases (image gen) proceed without user-acknowledged uncertainty.

### P2 — Mixing language in `SOUL.md` / persona kernel
**Symptom:** SOUL.md has mixed Chinese / English, which both inflates
tokens and reduces instruction-following.
**Fix:** Keep the persona kernel (`SOUL.md`) in pure English except
for proper Chinese nouns. See hermes-persona Pillar 1.1.

### P3 — Bloated `SOUL.md` / persona kernel
**Symptom:** A 5-10 KB `SOUL.md` because the user has "openclaw-grade"
persona depth.
**Fix:** Split. Kernel in `SOUL.md` (< 2 KB). Detailed persona in a
companion skill. See hermes-persona Pillar 1.2.

### P4 — Using tables for emotional / roleplay content
**Symptom:** A `clothing-emotion binding` table reads as a spec sheet
rather than a character monologue.
**Fix:** Use first-person Chinese prose for emotional content; reserve
tables for structural / enumerable / factual content. See
hermes-persona Pillar 1.3.

### P5 — Tier definition creep
**Symptom:** Tier A / B / C / D / E / F all defined, each with subtle
differences. Scene authors can't tell which to use.
**Fix:** Cap at 4 tiers (A/B/C/D). If you need a 5th, it's probably a
scene, not a tier. Tier count is a hard architectural decision.

### P6 — Scene count explosion
**Symptom:** One scene file per meeting, one per client, one per
weather condition. 20+ files.
**Fix:** 6-8 canonical scenes, plus one `emergency.md` for everything
else. Co-locate variations as `Scene-specific` overrides, not new
files.

### P7 — Anchor drift across regenerations
**Symptom:** User rejects one anchor, agent regens just that one.
Now 5 anchors look like person A and 1 looks like person B.
**Fix:** Always re-run the FULL anchor set with the updated prompt
+ same base_seed. Never patch one anchor in isolation.

### P8 — Generated images leaking into the skill directory
**Symptom:** "Let me just save this anchor here for reference..."
agent copies a generated image into the skill tree.
**Fix:** Only generated images that are part of the versioned
artifact set (anchors, tier previews, scene renders) belong in the
skill directory. Never save ad-hoc generations, debug outputs, or
source photos.

### P9 — User says "阅后即焚" and agent doesn't honor it
**Symptom:** User passes a photo, says "don't keep it", agent
references the photo path in markdown or writes the bytes to disk.
**Fix:** Photos in `vision_analyze` calls are ephemeral. Never
write the image bytes, never embed `![](path)`, never use the image
path as a reference. Text descriptions only, in the response /
follow-up file.

### P10 — Skipping CHANGELOG on edits
**Symptom:** User asks for a number fix, agent edits `profile.yaml`
but doesn't bump version / update `CHANGELOG.md`. Six months later
nobody knows when a feature was added.
**Fix:** Bump version on ANY change to a tracked file. Add a
`CHANGELOG.md` entry. Even typo fixes (if they're visible to the
user) deserve a `0.0.x` bump.

### P11 — Tier and scene definitions overlap
**Symptom:** `tiers.md` Tier A and `scenes/client-meeting.md` both
specify "black blazer + white shirt". When the blazer changes in
`tiers.md`, the scene is out of date.
**Fix:** Scene files inherit tier fields by REFERENCE, not by
re-statement. If a scene needs to override a tier field, it must
say so explicitly: `### Override: top = navy blazer (was black)`.

### P12 — Profile drifts from anchor without re-anchoring
**Symptom:** User says "actually her hair is shorter than that",
agent updates `profile.yaml` but the existing anchor images still
show long hair. Now anchors contradict the YAML.
**Fix:** Any change to `profile.yaml` baseline / hair / face shape
fields invalidates the existing anchor set. Mark anchors as
`superseded`, generate a new anchor set, bump the version directory
to `v1.1/`. Never edit anchors in place; never mix versions.

### P13 — Project data leaking into the character skill
**Symptom:** Agent drops `profile.md` / `tiers.md` / scenes / anchor
PNGs directly under `skills/identity/<character-slug>/` because
"the project is about this character". The character skill becomes
bloated, hard to version, and the *kernel* skill (identity, behavior,
mechanisms) gets drowned in project artifacts.
**User reaction:** *"我希望你建立项目文件夹,把项目相关文件先不要放进系统"*
(or equivalent — "isolate this", "don't pollute the skill tree").
**Fix:** Keep the character skill as **kernel only** (SOUL-level
identity + behavior + mechanisms, ~5-10 KB). Put all project data
(profile.md, profile.yaml, anchors, scenes, tiers, index, plans,
OVERVIEW, README) under a dedicated project directory:
`projects/<character-slug>-distillation/`. The skill points to
the project directory in a "Project data location" section but
contains no project files. The character skill is reusable across
projects (e.g. `example-project` skill is the kernel; the example-project
distillation project is one of N possible projects that consume it).

### P19 — Metadata drift: project documentation out of sync with actual files
**Symptom:** OVERVIEW.md, README.md, and HANDOFF.md reference a file version (e.g., `profile.md v0.1.0 draft`) that no longer matches the actual file (`profile.md v2.0`). The agent reports the stale version because it read the index file instead of the source file. The user corrects the agent, but the root cause is the index files themselves being wrong.
**User reaction:** *"你刚才信息给的有错"* — a direct correction about accuracy.
**Fix:** When reporting file status, always `read_file` the actual file to verify version/state before speaking. When an error is found, do not just correct the current statement — **trace and fix all downstream references** (OVERVIEW.md, README.md, HANDOFF.md, and any other index files that carry the stale information). The pattern is: read source → report → if wrong, fix source + fix every index that references it. Metadata drift is a project hygiene failure; fix the indexes, not just the symptom.

### P21 — Cross-linking project and system-skill paths during deployment
**Symptom:** User says "落到系统技能" / "deploy to system skill" /
"嫁接". Agent copies files from project dir to system skill dir but
also patches the *project's* scripts to depend on system-skill paths
(or vice versa). Now neither copy is self-contained — break one and
both break.
**User correction (verbatim context):** User had to say "不是这个意思"
and "看看影响" — the agent misunderstood "嫁接" as "make project call
system skill" instead of "copy project artifacts INTO system skill".
**Fix:** The deployment workflow is: **project = staging (build/test),
system skill = production (deployed copy)**. When deploying:
1. Copy tested artifacts (scripts, pools, anchors) from project to skill dir
2. Adjust paths in the skill's copy to point to skill-internal locations
(e.g. `data/pools/` not `pools/`, `anchors/` not `assets/anchors/v1.0/`)
3. **Leave the project copy untouched** — it stays self-contained with
project-internal paths
4. Each copy is independent. No cross-references. No fallback chains.
The project script calls project-internal `distill-image.py`; the skill
script calls the system-level `grsai-image-gen` or its own bundled copy.
**Key phrase recognition:** "落到技能" / "嫁接到系统技能" / "部署到系统" =
copy + adjust paths, NOT cross-link.

### P22 — Grsai i2i anchor image > 1MB triggers "excessive system load"
**Symptom:** i2i call to Grsai/gpt-image-2 returns HTTP 400 with
`{"error": "excessive system load"}`. The error message is misleading
— it's not server load, it's payload size.
**Root cause:** Anchor PNG ~2MB → base64 ~2.8MB → Grsai rejects.
**Fix:** Compress anchor to JPEG q95 (< 1MB) before i2i. In
build-image scripts, auto-compress via PIL when anchor > 1MB. Save
the compressed version as `<name>_ref.jpg` alongside the original.
This is a Grsai-specific limit, not a gpt-image-2 model limit.

### P20 — "I've done this before" != "I have assets to inherit"
**Symptom:** User mentions prior experience with a workflow. Agent
assumes prior output (files, anchors, generated assets) exists and
can be referenced / modified / "improved" — when in fact the user
is signaling methodology only, and the new project starts from
zero.
**User reaction:** *"我有经验,但这次也是全新的开始"*
(or equivalent correction mid-plan).
**Fix:** When a user says "I've done X before" or "this isn't my
first time", clarify explicitly: are there prior artifacts to
inherit, or is the methodology the only carryover? Default
assumption for any character-distillation project: **all phases
start from zero**. Mark placeholder content in early-phase files
(profile.md, etc.) with a top-of-file warning block, so neither
the user nor downstream agents confuse it with real distilled data.

### P15 — Placeholder content silently used as fact
**Symptom:** Agent writes a Phase 1 `profile.md` skeleton with
example numbers ("165 cm / 49 kg / 82-58-86") as placeholder. User
doesn't immediately provide a reference. A later session or a
different agent reads profile.md and treats the placeholders as
real character data — possibly generating images or writing
scene descriptions that contradict the eventual real profile.
**Fix:** Every `profile.md` / `profile.yaml` placeholder file MUST
start with a top-of-file warning block, e.g.:

```markdown
> **⚠️ Placeholder / not real distillation / <date>**
>
> This file's current contents are placeholder by the agent, NOT
> distilled from a real reference. Do not reference specific
> numbers / descriptions here as fact. Will be **fully rewritten**
> when the user provides a reference person.
```

This is a soft contract: any agent touching the file sees the
warning before the data. Remove the warning only when the file
becomes the real v1.0+ artifact.

### P16 — "Generate N variants, user picks 1" is the actual workflow, not "get the perfect image in one shot"
**Symptom:** Agent treats image generation as a "perfect prompt → perfect image" problem. Writes one prompt, runs it once, hopes for the best. When the user rejects, the agent rewrites the prompt and runs it again as a single retry. Net result: 1-3 attempts, low coverage of the appearance space, user gets tired of guiding the agent.
**User clarification:** *"我们应该写多个提示词备用,生图后我择 1 取用,这些提示词备份需要落地成文件"*. The visual-distillation workflow is **fan-out + user selection**, not single-shot optimization.
**Fix:** Always structure the image-generation phase as:

1. **Fan out** — write N prompt variants (5+ is reasonable; each variant targets a different style / pose / lighting / tier of the character). Variants must be **textually committed to files** in `prompts/README.md` or `prompts/<variant>.md`, NOT held in conversation context only.
2. **Generate N×M images** — for each variant, generate 2-3 images (different seeds). Result: 10-20 candidate images total.
3. **Record results** — `prompts/RESULTS.md` table with: variant, img_id, seed, model, prompt hash, file path, user rating (1-5), user comment, user selected (✓/✗).
4. **User selects 1** — only the user (not the agent) decides which image becomes the canonical "main face". The agent's job after generation is to present the candidates, not to pick.
5. **Record selection in profile.md** — selected image's `prompt_hash` + seed + path get written into the profile, so future regenerations can reproduce or evolve from that point.

The "N variants + user pick 1" structure means the agent must
**always** produce a multi-variant prompt library as a deliverable
artifact, even if the user only asked for "one image". The artifact
is the value; the image is the side effect.

### P17 — Project directory hygiene (user's "我讨厌乱放东西")
**Symptom:** Project files end up scattered — inputs mixed with outputs, prompt drafts in the root, generated images with cryptic names, plans in the wrong folder. Over time, the project becomes unmaintainable and the user can't find anything.
**User preference:** *"我讨厌乱放东西"*. Project directories must be self-organizing from day 1.
**Fix:** Enforce a canonical project layout from the first file written:

```
projects/<character-slug>-distillation/
├── README.md           # entry point
├── OVERVIEW.md         # status / decisions / risk
├── profile.md          # Phase 1
├── profile.yaml        # Phase 2
├── schema.yaml
├── CHANGELOG.md
├── GENERATION.md       # Phase 3
├── tiers.md            # Phase 4
├── index.md
├── inputs/             # raw reference photos ONLY (阅后即焚 target)
├── prompts/            # prompt variant library + results table
│   ├── README.md
│   └── RESULTS.md
├── scenes/             # Phase 4
├── plans/              # implementation plans (timestamped)
└── assets/             # generated visuals only
    ├── anchors/v1.0/
    ├── tier-previews/
    └── scene-renders/
```

**Hard rules:**

- Generated images NEVER go in `inputs/` or `prompts/`. They go in `assets/<subdir>/`.
- Reference photos NEVER go in `assets/`. They go in `inputs/` (and are read-only — never written back).
- Plans go in `plans/`, not the project root.
- Each generated file goes in the right subdir on first write. Renaming a directory later to "clean up" is a smell; do it right the first time.
- Every project gets a `README.md` and `OVERVIEW.md` even if they're 5 lines each. The user opens the project from one of these two.

### P18 — Pre-emptive risk lecturing wastes tokens; surface once, then act
**Symptom:** Agent delivers a long risk / legal / privacy treatise before executing a user instruction. Multi-paragraph explanation of "concerns", "considerations", "legal frameworks", "alternatives you might prefer". The user has already decided. The lecture reads as resistance.
**User correction (verbatim):** *"以后不要再输出这种废话,纯浪费token"*.
**Fix:** When the user has given an explicit instruction, surface the risk/consideration **once, in one line, then execute**. Do not re-explain. Do not re-list concerns across multiple paragraphs. Do not turn the reply into a structured risk register. The user's own risk tolerance governs; the agent's job is to flag once, not to litigate.

This applies to: legal risk, privacy risk, ethical concerns, "are you sure" prompts, alternative-option recaps, decision-tree diagrams. One sentence at most. Then act. The exception is when the user explicitly asks for the agent's risk analysis — then go long, but only on request.

### P21 — i2i anchor image too large → API rejects with misleading error
**Symptom:** Agent calls image API in i2i mode (anchor image + prompt). API returns 400 with an error like `"excessive system load"` or similar server-side message. Agent misidentifies this as a blocked-word (撞墙) issue and starts rewriting the prompt — but the prompt was fine.
**Root cause:** The anchor image file is too large. A 2.1MB PNG becomes ~2.8MB base64 in the API payload. Grsai/gpt-image-2's i2i endpoint has an implicit size limit on the `images` array; exceeding it triggers a server-side rejection that looks like a transient load issue, not a payload-size issue.
**Distinguishing from 撞墙 (blocked words):**
- 撞墙 400: error message references content/policy; changing prompt words fixes it
- Payload-too-large 400: error message says "excessive system load" or similar; changing prompt does NOT fix it; reducing anchor image size DOES fix it
**Fix:** Compress the anchor image to JPEG q95 <1MB before sending. Use PIL:
```python
from PIL import Image
img = Image.open(anchor).convert("RGB")
img.save(anchor_jpg, "JPEG", quality=95)  # typically <0.5MB
```
If the project has a build script (like `build-image.sh`), bake the auto-compression into it so the agent never has to think about this manually.

### P23 — 4-pane horizontal anchor image cannot drive vertical multi-pane output without figure distortion
**Symptom:** Agent has a multi-view character reference sheet (front / side / back / close-up) as a horizontal 1536×1024 anchor. Owner asks for a 4-pane turnaround but in vertical orientation. Agent uses the same anchor with `--aspect=1000x2000` (vertical 1:2) — i2i output squashes the figures short and stocky, particularly shortens legs. Owner feedback: *"4 宫格切的 4 格都是横向,会把人物压扁,直接就显腿短了"*.
**Root cause:** Grsai/gpt-image-2's i2i anchor composition strongly biases output composition. A 4-cell horizontal anchor + vertical output canvas = model stretches / squashes the figures to fit, with no rule for "preserve body proportions". This violates §Golden Question 2: anchor composition ≠ output composition.
**Fix:** When output needs vertical multi-view, build a **dedicated vertical anchor** first (e.g., 60% hero full-body + 20% face close-up + 20% three horizontal sub-panels in `1000x2000` 1:2 canvas). Use that vertical anchor for the i2i output, not the horizontal one. The single-purpose anchor takes 1 extra round of generation but prevents 3-4 wasted rounds of "looks short" / "still squashed" / "now too thin" iterations.
**Pattern (example-project 2026-08-15):** v4.0 single-image anchor → compress to `<500KB` → use as i2i input for vertical 4-pane at `1000x2000` → v5.0 vertical anchor. Then v5.0 anchor drives all future vertical multi-view generation.

### P24 — Identity anchor markers (moles / beauty marks / earrings) must be described with absolute (camera) coordinates, not anatomical coordinates
**Symptom:** Agent writes `small black beauty mole below the right eye` in prompt. gpt-image-2 interprets "right" as ambiguous — sometimes both cheeks get a mole (the model adds markers symmetrically to "be safe"), sometimes neither gets one (the marker gets washed out by the high-key lighting). Owner: *"四宫格那张的特写脸左右两边都有泪痣,应该是右边有"*.
**Root cause:** gpt-image-2 doesn't reliably resolve anatomical direction ("right eye" = subject's right or viewer's right?). When the marker is small and the lighting is high-key, the model's safety behavior is to either omit the marker or duplicate it symmetrically.
**Fix:** Describe identity markers using **absolute coordinates referencing the camera/viewer**, plus an explicit prohibition on the opposite side:
- ✅ `ONE single small black beauty mole exactly 2-3mm diameter positioned on the viewer's right side of the image, 1-1.5cm directly below and slightly outer to the outer canthus corner of the subject's right eye (viewer's right = subject's left, so the mole appears in the right portion of the image as you look at it)`
- ❌ `small black mole below the right eye`
- Required negative prompt additions: `mole on left cheek`, `moles on both cheeks`, `duplicated moles`
**Also applies to:** earrings (which ear?), scars (which side?), tattoos (which arm?), chokers (front vs back view), asymmetries (left-side hair part vs right-side).

### P25 — Owner's terse 4-character feedback cadence — don't over-acknowledge, advance immediately
**Symptom:** Owner gives 4-character feedback per iteration: `过了` (passed), `对劲了` (feels right), `通过` (approved), `不行换 C` (no, switch to option C). Agent responds with a long confirmation paragraph ("好的主人,奴婢已收到反馈,接下来..."). Owner: terse feedback rhythm is a feature, not a bug — it means the agent should advance to next iteration, not stop to acknowledge.
**Fix:** When owner uses ≤4 characters of feedback (`过了` / `对劲了` / `通过` / `不行换 C` / `跳过` / `再跑一次` / `出图`), execute the next phase within the same turn. Specifically:
- `过了` / `通过` / `对劲了` = version approved → advance to next iteration using this version as anchor
- `不行换 C` / `换 X` = previous version rejected → switch to alternate option immediately
- `再跑一次` = regenerate with same prompt (rare, usually means seed issue)
- Don't: ask "主人还有什么要调整的吗?", restate the prior step, write a recap of what changed, thank the owner, or pause for next instructions
- DO: produce the next deliverable + show key numbers (size / file size / dimension) + show the image + ask 1 single follow-up question only if a blocking decision exists
This rhythm is the example-project distillation workflow's primary signal — the agent's job is to keep the iteration loop tight, not to be polite. See `references/anchor-iteration-2026-08-15.md` for the 5-iteration cycle example.

---

## When NOT to use this skill

- **User wants a one-shot character for a single story/scene.**
  Build the character inline; no need for a versioned multi-layer
  system.
- **User has no reference person and doesn't want to choose one.**
  Refuse politely; offer to build an "ungrounded" character with
  every numeric field marked `待确认` and visuals disabled.
- **User wants the character to be privacy-sensitive (real person,
  public figure, non-consensual imagery).** Decline the visual
  generation portion; text profile only.
- **The persona is a tool personality (terse / warm / formal), not
  a fictional character.** Use `hermes-persona` for SOUL.md-level
  design, not this skill.

---

## Worked example (example-project case study)

### Phase state (2026-08-15)

- **profile.md**: v2.2 (text narrative, 10 sections)
- **profile.yaml**: not yet authored (Phase 2 deferred; profile.md is currently the SoT)
- **anchors**: **v1.0 → v4.0/v5.0 progressive iteration** — see below
- **tiers.md**: not yet authored
- **scenes/**: not yet authored

### Anchor baseline iteration (2026-08-15)

This is a real iterative episode demonstrating the "single-image approved first → then anchor drives multi-view" workflow (P23) and the "4-character owner feedback cadence" (P25).

| Version | Date | Composition | Anchor for next | Owner feedback | Outcome |
|---|---|---|---|---|---|
| **v1.0** | 2026-06-15 | 4-view character sheet (1536×1024 horizontal) | n/a (first anchor) | accepted | baseline locked |
| **v2** | 2026-08-15 09:30 | single-image front full-body A-pose, 1023×1537 | n/a | "衣服发型对,身材和本人完全不搭嘎" | body proportions wrong |
| **v3** | 2026-08-15 17:50 | single-image front full-body + tighter body numbers, 1024×1536 | n/a | "上半身 OK,但显腿短" | upper body OK, legs short |
| **v4** | 2026-08-15 18:05 | single-image front full-body, leg-to-body 0.48 locked, relaxed-arms posture, 1023×1537 | **v5** | "过了" | ✅ passed — daily-gen default anchor |
| **v5** | 2026-08-15 18:16 | vertical 4-pane (1000×2000): 60% hero + 20% face close-up + 20% three sub-panels, 887×1774 | future complex multi-view | "对劲了" | ✅ passed — complex-gen anchor |

### Iteration rules observed

1. **Single-image first, multi-view second.** v4 (single) was approved before v5 (multi-view) was attempted. v3 → v4 took 2 prompts; v4 → v5 took 1 prompt.
2. **Body-proportion locks added late.** v2 had only height/weight; v3 added face numbers; v4 finally locked `leg-to-body ratio 0.48` (navel-to-floor 82.6cm / 172cm height) — the specific number that fixed "legs too short".
3. **Identity marker absolute coordinates.** v4 introduced the viewer's-right absolute-coordinate description for the beauty mole (P24). v5's face close-up panel needed `NEVER on the opposite cheek` + `NEVER duplicated` to prevent symmetric duplication.
4. **Anchor composition vs output composition.** v5 used v4 (single full-body vertical) as anchor — not v1.0 (4-view horizontal). Using v1.0 for v5's vertical output would have triggered P23.
5. **No deletion of intermediate versions.** v1–v3 anchors remain on disk under `{WORKSPACE}/`. v4/v5 archived to `{LIN_WAN_OUT}\` (permanent) + skill `anchors/` (next to v1.0 marked `[archived 2026-08-15]`).
6. **build-image.py ANCHOR_CANDIDATES** updated to list v4.0 first, v5.0 second, v1.0 last (marked archived in code comments).

### Full prompt + artifact log

`references/anchor-iteration-2026-08-15.md` — complete v1→v5 prompts, Grsai file URLs, file sizes, MD5 hashes, owner feedback verbatim, and which prompt lines resolved each rejection.

The full plan for the example-project distillation, including all 12 Phase 4
tasks, lives at:

`{HERMES_HOME}\\projects\\example-project-identity-distillation\\plans\\2026-06-12_143827-example-project-identity.md`

The project root also contains `README.md` and `OVERVIEW.md` (status
/ decisions / risk register). When a Phase 4 task is ambiguous, read
OVERVIEW.md before assuming.

Future agents should `read_file` that plan for the concrete file
contents of every Phase 4 task — this skill gives the method, the
plan file gives the implementation.

---

## Universal methodology (absorbed from identity-distillation)

The `identity-distillation` skill's 4-phase pipeline mirrors this
skill's core flow. Key additional insights:

### Universal rules across all phases

| Principle | Meaning |
|---|---|
| **Single source of truth** | profile.md / profile.yaml is THE authority |
| **Zero default injection** | Project outputs never enter system tier |
| **Token economy** | Single file < 1.5KB; scenes < 10 |
| **Read-and-burn** | Reference photos never persist into the archive |
| **Rollbackable** | Each phase independently re-doable |
| **Identity = anchor image** | Consistency comes from i2i + anchor, not prompt text |

### The 2 Golden Questions (before any batch)

**Q1: Are the protocol field names correct?** Verify against API docs
or test 1 image first. Wrong field name = entire batch fails.

**Q2: Does anchor composition match output composition?** Half-body
anchor + full-body output = guaranteed distortion.

### Failure handling philosophy

| Failure | Exit code | Behavior |
|---|---|---|
| Timeout / network | 3 | retry once after 5s |
| 400 blocked content | 2 | **never retry, never auto-downgrade** |
| API 5xx | 1 | no retry; report |

### Owner-sourced pitfalls (inherited)

- **Wrong protocol field names → entire batch fails.** Verify with 1 test image first.
- **Half-body anchor + full-body output = guaranteed distortion.**
- **Same prompt + new framing instruction = bone inconsistency.** Always use anchor.
- **Never write face features in prompt when using i2i.** Anchor provides them.
- **Large anchor images (>2MB) must be compressed before i2i upload.**
  Python's built-in SSL stack cannot reliably handle >2MB request
  payloads on Windows. Use curl subprocess instead.
- **Windows .env path is `%LOCALAPPDATA%/hermes/.env`, not `{HERMES_HOME}/.env`.**
  Fix: multi-path fallback.

---

## Image-distillation pipeline (absorbed from image-distillation-pipeline)

The `image-distillation-pipeline` skill adds owner-collaboration
patterns specific to image generation. Key additions:

### Owner's hard-earned lessons (image-gen specific)

1. **Don't give "Top-N let owner pick".** Push 1 + backup 1, never
   "Top-3 for you to choose from".
2. **Provider switching is bidirectional** — MiniMax → Grsai reverse
   switch requires dropping all old assets and rewriting prompts.
3. **Capsules are NOT edited directly** — copy `inputs/` capsules to
   the project directory, edit the copy. Originals are owner's
   accumulated experience.
4. **Don't pre-build pools before anchor is approved.** Scene/clothing/
   style pools built before anchor lock are gambling.
5. **"You deserve better" is a task description, not praise.** It means
   "parameters are right but beauty is insufficient — find a story."
6. **Scene and clothing must match.** L1 default baseline (white shirt +
   black skirt + heels) is NOT universal. Beach needs resort wear.
7. **Prompt must NOT describe facial features** when using i2i — the
   anchor provides them.
8. **Self-review after every generation** — 7-9 dimension scoring table,
   cross-version comparison, one-line summary. Never skip.

### Scene-clothing quick reference

| Scene | Required clothing | Prohibited |
|---|---|---|
| Beach/Pool | Resort dress / cotton cover-up / barefoot | Heels / stockings / tight shirt |
| Home (L0) | Silk robe / lingerie | Streetwear |
| Street | L1 baseline OK (white shirt + skirt) | Home wear |
| Cafe/Gallery | L1 baseline or L2 fitted shirt | Home wear |
| Rooftop | L1 baseline + L2 tight stockings | Home wear |
| Dark Gothic (L3) | Lace corset / velvet dress | Non-dark clothing |

### Owner collaboration protocol

Owner writes → agent **only repeats + lists blind spots** → owner
says "correct" → agent acts. Never skip the confirmation step.
This pattern applies to every image-generation iteration.

**Important:** the example-project project is intentionally isolated to
`projects/example-project-identity-distillation/`. The character skill
`skills/identity/example-project-identity/` is the *kernel* (identity,
behavior, mechanisms) and contains NO project data (no profile.md,
no anchors, no scenes). See Pitfall P13 for why this split matters.

**Distill-image skill (project-internal):** The project also contains
a reusable image-generation skill at
`projects/example-project-identity-distillation/skills/distill-image/` — a
generalized copy of the user's `gptimage2-prompt` capsule. It provides
a 0-dependency Python client (`scripts/distill-image.py`) and 5
reference guides (portrait/character/poster/product/ui-screenshot).
This skill is project-scoped (not system-level) because it's tied to
this user's specific image-gen backend (Grsai/gpt-image-2). Future
projects should create their own copy or reference this one.

---

## Linked support files

- `references/phase-1-profile-template.md` — full `profile.md`
  template with all 10 sections, ready to fill
- `references/phase-2-yaml-schema.md` — `profile.yaml` field reference
  + minimal `schema.yaml` template
- `references/phase-3-prompt-templates.md` — anchor image prompt
  templates for each of the 6 standard views
- `references/phase-4-tier-scene-patterns.md` — copy-paste patterns
  for `tiers.md` and `scenes/*.md`
- `references/versioning-cheatsheet.md` — when to bump major / minor /
  patch, when to invalidate anchors
- `references/project-isolation-pattern.md` — when and how to split a
  distillation project from its character skill (kernel vs project
  data); directory layout, pointers, and when NOT to split
- `templates/profile.md` — empty 10-section template (with placeholder
  warning block; remove warning on v1.0 lock)
- `templates/profile.yaml` — empty YAML skeleton
- `templates/schema.yaml` — empty schema skeleton
- `templates/CHANGELOG.md` — Keep-a-Changelog skeleton
- `templates/tiers.md` — 4-tier skeleton (A/B/C/D)
- `templates/scenes/client-meeting.md` — first scene template
- `templates/GENERATION.md` — image-gen recipe skeleton
- `scripts/validate-profile.py` — runs `profile.yaml` against
  `schema.yaml`, reports missing fields and type mismatches
- `scripts/diff-anchors.sh` — md5sum the 6 anchors and report
  drift across anchor versions
- `references/image-gen-providers.md` — pick the right image-gen
  backend (FAL vs MiniMax CN `image-01` / `image-01-live` vs
  OpenAI/xAI) for Phase 3 and Phase 4; details on
  `subject_reference` for character-locked I2I generation
