# Anchor Baseline Iteration — example-project case study, 2026-08-15

> **Purpose:** Session-specific detail for the example-project anchor baseline iteration
> on 2026-08-15. Documents v1.0 → v4.0 (single) → v5.0 (vertical 4-pane) cycle.
> Companion to SKILL.md §Worked example (example-project case study). Read this for
> the concrete prompts, file hashes, and owner-feedback verbatim; read SKILL.md
> for the class-level methodology.

---

## Why this iteration happened

The example-project project had v1.0 as the locked visual baseline since 2026-06-15:
`anchors/example-project-anchor-v1.0.png` — a 4-view character sheet provided by the
owner. On 2026-08-15 the owner asked for two new images driven from a fresh
anchor of a real photo of the character (not the v1.0 reference sheet):

1. Single full-body front pose, athletic wear (sports bra + bike shorts)
2. Character design turnaround (4-pane front/side/back/face)

The session produced **5 distinct prompt versions** before the owner accepted
two of them as the new daily-default anchors. This document logs every
version, every rejection, and every fix.

---

## Iteration log

### v1.0 — historical baseline (NOT re-run on 2026-08-15)

- **File:** `{LIN_WAN_OUT}\distill_edit_1786606001124_0.png`
- **Origin:** owner-provided 2026-06-15, locked
- **Status as of 2026-08-15:** `[archived 2026-08-15]` — still on disk, no longer the
  i2i default. build-image.py ANCHOR_CANDIDATES lists it last.

### v2 — 2026-08-15 09:30, two outputs

**Inputs:**
- Anchor: `{WORKSPACE}/anchor_compressed.jpg` (471KB, derived from owner-provided
  real photo, NOT from v1.0)
- Prompt: simple outfit + pose description with `--ar 3:4` / `--ar 16:9` MJ-style
  aspect ratio flags (which Grsai/gpt-image-2 does NOT honor — only the
  `--aspect` flag works)

**Outputs:**
- `img1_front_pose.png` 1024×1537, 1.29MB
- `img2_turnaround.png` 1536×1024, 1.54MB

**Owner feedback:** *"衣着,发型。图片结构。…出了头,身材和你本人完全不搭嘎"*

**Diagnosis:**
- Clothing and hairstyle correct (anchor preserved those).
- Body proportions drifted toward Western model default (broader shoulders,
  shorter legs relative to torso, larger bust).
- Prompt lacked explicit height/weight/bust-waist-hip numbers.

### v3 — 2026-08-15 17:50, two outputs

**Inputs:**
- Anchor: same `anchor_compressed.jpg`
- Prompt: added hard body numbers from `profile.md §0` (172cm / 48kg /
  head-to-body 1:8 / bust 84cm B-cup modest / waist 58cm / hips 87cm /
  waist-hip differential 29cm) + 9 skeletal features + signature markers
  (hime cut + beauty mole) + Rembrandt key light + Canon EOS R5 + 85mm
  f/1.4 + anti-western-model negative prompt.

**Outputs:**
- `img1_front_pose_v3.png` 1024×1536, 1.65MB
- `img2_turnaround_v3.png` 1536×1024, 1.61MB

**Owner feedback:** *"单张的上半身没问题,但是显腿短。"*

**Diagnosis:**
- Upper body correct (face, bust, hair).
- Legs visually short. Root cause: Grsai's default leg-to-body ratio is
  Western-model ~0.50–0.53, but East-Asian reference is 0.46–0.48.
- 1:8 head-to-body ratio honored but leg length was not separately locked.
- A-pose with "arms slightly away from sides" spread the shoulder line,
  further compressing the lower body visually.

### v4 — 2026-08-15 18:05, ONE output (the daily-default anchor)

**Inputs:**
- Anchor: same `anchor_compressed.jpg`
- Prompt additions over v3:
  - **NEW:** `leg-to-body ratio 0.48 (navel-to-floor 82.6cm out of 172cm total height), long-legged Asian physique not Western short-leg proportions`
  - **CHANGED:** A-pose → `relaxed arms hanging naturally close to the sides of the torso (NOT spread out in A-pose), palms facing inward toward thighs, feet together with heels touching`
  - **NEGATIVE:** added `short legs`, `A-pose arms spread wide`, `arms away from sides`
  - **OUTFIT:** bike shorts `ending mid-thigh lengthening the visual line of the legs`

**Output:**
- `{WORKSPACE}/img1_front_pose_v4.png` 1023×1537, **1.48MB**
- **MD5:** `6a8ff9c56791de7698f5477b4169bb41`
- Compressed for i2i reuse: `{WORKSPACE}/anchor_v4_compressed.jpg` 103KB

**Owner feedback:** *"过了"*

**Outcome:** ✅ **APPROVED** as new daily-default anchor. Archived to:
- `{LIN_WAN_OUT}\img1_front_pose_v4.png` (permanent)
- `skills\identity\example-project-identity\anchors\example-project-anchor-v4.0-single.png`
- `skills\example-project\anchors\example-project-anchor-v4.0-single.png`

build-image.py ANCHOR_CANDIDATES now lists v4.0 first.

### v5 — 2026-08-15 18:16, ONE output (the complex-multi-view anchor)

**Inputs:**
- Anchor: `{WORKSPACE}/anchor_v4_compressed.jpg` (103KB, derived from v4)
- Why v4 and not v1.0? — v1.0 is a 4-view horizontal sheet. Using v1.0 as
  i2i anchor for a vertical output canvas would have triggered P23
  (4-pane horizontal anchor → vertical multi-pane output = squashed figures).
- Prompt: 3-row composite layout — Row 1 top 60% hero full-body front /
  Row 2 middle 20% face close-up with absolute-coordinate beauty mole /
  Row 3 bottom 20% three equal horizontal sub-panels (side / back / outfit
  detail). All body numbers delegated to the v4 anchor (not re-typed in
  prompt) — this is the "image carries the body, prompt carries the layout"
  principle.

**Output:**
- `{WORKSPACE}/img_4pane_vertical_v5.png` 887×1774 (Grsai's actual
  rendering at 1:2 aspect — close to the requested 1000×2000), **1.44MB**
- **MD5:** `496aa0eef8fc717509f21d292b10e6be`
- Compressed for i2i reuse: `{WORKSPACE}/anchor_4pane_vertical_v5_compressed.jpg` 118KB

**Owner feedback:** *"对劲了"*

**Outcome:** ✅ **APPROVED** as new complex-multi-view anchor. Archived to:
- `{LIN_WAN_OUT}\img_4pane_vertical_v5.png` (permanent)
- `skills\identity\example-project-identity\anchors\example-project-anchor-v5.0-4pane-vertical.png`
- `skills\example-project\anchors\example-project-anchor-v5.0-4pane-vertical.png`

build-image.py ANCHOR_CANDIDATES now lists v5.0 second (after v4.0).

---

## Fix map — which prompt change resolved which rejection

| Rejection | Fix in next prompt |
|---|---|
| "身材不搭嘎" (body proportions off) v2 → v3 | Hard numbers (172cm / 48kg / 84-58-87) + 9 skeletal features + Rembrandt light + Canon EOS R5 + anti-western-model negatives |
| "显腿短" (legs short) v3 → v4 | **Leg-to-body ratio 0.48 (navel-to-floor 82.6cm / 172cm)** + relaxed-arms (no A-pose) + heels together |
| "泪痣位置错 / 单张没泪痣" v3 → v4 | Absolute coordinates for beauty mole: `viewer's right side of the image, 1-1.5cm directly below and slightly outer to the outer canthus corner of the subject's right eye (viewer's right = subject's left, so the mole appears in the right portion of the image as you look at it)` + negatives `mole on left cheek`, `moles on both cheeks`, `duplicated moles` (P24) |
| "塑料感 / 油" (plastic / oily skin) v3 → v4 | Rembrandt key light + Canon EOS R5 + visible pores / subsurface scattering / micro imperfections / vellus hair / negatives `waxy skin`, `porcelain doll skin`, `airbrushed`, `beauty filter`, `instagram filter` |
| "4 宫格横图压扁身材" (4-pane horizontal squashes figures) implicit in v3 owner-feedback → v5 design | **Vertical 4-pane at 1000×2000 with 60% + 20% + 20% row layout**, anchored by v4 (vertical single), not v1.0 (horizontal multi-view) (P23) |

---

## Owner feedback cadence observed

| Owner said | Agent action | Round-trip time |
|---|---|---|
| "结果不理想。…出了头,身材和你本人完全不搭嘎。帮我修改提示词,让身材也和你贴合。" | Restate + 2 column-style options + start v3 next iteration | ~2 minutes |
| "A,同时把第一版删掉" | Drop v2 to disk, run v3, deliver | ~3 minutes |
| "单张的上半身没问题,但是显腿短。我知道了, 你先做单张, 通过后再用新的单张生 4 宫格" | Pivot to single-image-first workflow, defer 4-pane to next round | ~1 minute |
| "直接重试,grsai 哪来的墙" | Re-run v4 (the 400 was a Free-plan quota, not 撞墙词) | ~30 seconds |
| "过了, 出 4 宫格吧" | Run v5 with v4 as anchor | ~2 minutes |
| "不成啊, …4 宫格也用竖图比例" | Re-architect v5 to vertical layout, run v6 (= this v5) | ~3 minutes |
| "对劲了, 把 2 张通过的图存到 identity 参考图文件夹, 改 identity 技能, …老的参考图不删" | A/B/C option menu, accept A, archive + patch 3 skills + 1 project file | ~5 minutes |
| "2 张通过的图是那 2 张参考图, 不是那张街拍" | Re-interpret "2 张" = v4 + v5 (not street shot), continue A plan | ~30 seconds |

Pattern: each round-trip is **2-5 minutes**. The agent never asks
"主人还有什么要调整的吗?" after a pass/fail. The agent advances to the
next version or next task in the same turn. (See SKILL.md P25.)

---

## What stayed the same across all 5 versions

- Anchor: `anchor_compressed.jpg` (471KB, derived from the owner's real photo,
  never the v1.0 reference sheet)
- Hair: hime cut + high messy bun + two loose temple strands
- Signature markers: beauty mole + hime cut
- Hard numbers: 172cm / 48kg / bust 84cm B-cup / waist 58cm / hips 87cm
- Mood: doll-like + 甜美温柔 + 中性平静

## What changed across versions

| Field | v2 | v3 | v4 | v5 |
|---|---|---|---|---|
| Aspect ratio syntax | `--ar 3:4 / --ar 16:9` (MJ, invalid) | `--ar 3:4 / --ar 16:9` | `--aspect 1024x1536` (Grsai) | `--aspect 1000x2000` |
| Body numbers | none | hard 172/48/84-58-87 | + leg-to-body 0.48 | delegated to v4 anchor |
| Skeletal features | none | 9 features | 9 features | delegated to v4 anchor |
| Skin rendering | "high-key studio lighting" | "Rembrandt + Canon EOS R5" | + pores/subsurf/velius | delegated to v4 anchor |
| Beauty mole | "below the right eye" | "1-1.5cm below right eye" | viewer's right absolute coords + negatives | inherits v4 |
| Pose | A-pose | A-pose | relaxed arms + heels together | inherits v4 |
| i2i anchor | `anchor_compressed.jpg` | `anchor_compressed.jpg` | `anchor_compressed.jpg` | `anchor_v4_compressed.jpg` |
| Layout | single | single + 4-pane | single | vertical 4-pane (60+20+20) |

---

## File-system snapshot (after iteration, as of 2026-08-15 18:30)

```
{LIN_WAN_OUT}\                       [permanent]
├── (10 historical exampleproject_*.png + cafe + distill_edit)
├── img1_front_pose_v4.png          ← NEW daily-default anchor
└── img_4pane_vertical_v5.png       ← NEW complex-multi-view anchor

{HERMES_HOME}\skills\identity\example-project-identity\anchors\
├── example-project-anchor-v1.0.png         [archived 2026-08-15]
├── example-project-anchor-v1.0_compressed.jpg [archived]
├── example-project-anchor-v1.0_jpg.jpg     [archived]
├── example-project-anchor-v4.0-single.png  ← NEW
└── example-project-anchor-v5.0-4pane-vertical.png  ← NEW

{HERMES_HOME}\skills\example-project\anchors\
├── example-project-anchor-v1.0.png         [archived]
├── example-project-anchor-v1.0_jpg.jpg     [archived]
├── example-project-anchor-v4.0-single.png  ← NEW
└── example-project-anchor-v5.0-4pane-vertical.png  ← NEW

{WORKSPACE}/                       [intermediate, NOT permanent]
├── anchor_compressed.jpg           (471KB, v1 anchor for v2/v3/v4)
├── anchor_v4_compressed.jpg        (103KB, v4 anchor for v5)
├── anchor_4pane_compressed.jpg     (104KB, horizontal-4pane, NOT used for v5)
├── anchor_4pane_vertical_v5_compressed.jpg (118KB, vertical-4pane, for future)
├── anchor_street_v4_compressed.jpg (471KB, street photo anchor — not used for v5)
├── prompt{1,2}_{v2,v3,v4}.txt      (every prompt version)
├── prompt_4pane_vertical_v5.txt
├── prompt_street_v4.txt
├── prompt_street_v5_vertical.txt
├── img1_front_pose_v4.png          (intermediate copy)
├── img_4pane_vertical_v5.png       (intermediate copy)
├── img_street_v4.png               (横图街拍)
└── img_street_v5_vertical.png      (竖图街拍, 主人"对劲了"那张, NOT 归档到 permanent)
```

The intermediate `{WORKSPACE}/` files are kept for re-runs and audits
but are NOT in the permanent archive. The permanent archive is the
`example-project-output/` directory + the skill `anchors/` directories.

---

## Lessons captured for SKILL.md

This session generated 3 new class-level pitfalls that are now codified in
SKILL.md (P23, P24, P25) and 1 worked-example expansion. Specifically:

- **P23 — 4-pane horizontal anchor cannot drive vertical output without
  distortion.** v5's vertical 4-pane was anchored by v4 (vertical single),
  not v1.0 (horizontal multi-view). This avoided a 3-4 round correction cycle.

- **P24 — Identity markers must use absolute (camera) coordinates, not
  anatomical coordinates.** v4's beauty mole description used viewer's right
  + NEVER-on-opposite-cheek + NEVER-duplicated negatives. v3's "below the
  right eye" produced either no mole or a symmetric mole on both cheeks.

- **P25 — Owner's 4-character feedback cadence.** "过了" / "对劲了" /
  "通过" / "不行换 C" each round-trip was 2-5 minutes. The agent never asked
  "还有什么要调整的吗" after a verdict — it advanced.

The user later independently asked for the full v4 + v5 archive procedure,
which became a separate `example-project skill` patch (v1.6.0) — see that skill's
changelog for the build-image.py ANCHOR_CANDIDATES reordering.