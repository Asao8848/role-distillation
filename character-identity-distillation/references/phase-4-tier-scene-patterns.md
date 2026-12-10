# Phase 4 — Tiers and Scenes — writing patterns

Long-form companion to SKILL.md's Phase 4 section. Concrete patterns
for `tiers.md` and `scenes/*.md`.

## tiers.md — full pattern

The key principle: **each tier is self-contained**. A scene file
should be able to read a tier and get everything it needs without
going back to `profile.yaml`. This is a deliberate DRY trade-off —
tiers duplicate some profile content, but it makes scenes
self-documenting and prevents "field is missing in tier B" bugs.

```markdown
# Tiers — 档位定义

> Owner-tunable tier definitions. Scene files MUST inherit from this
> file. Scene files MUST NOT re-define fields that exist here.

## Tier A — Formal 正装

### 适用场景
- (1-3 bullet points)

### 完整配置
- 上身: (specific)
- 下身: (specific)
- 内搭: (specific)
- 腿: (specific)
- 鞋: (specific, with heel height)
- 包: (specific, optional)
- 首饰: (specific, list)
- 妆容: (L0/L1/L2/L3)
- 发型: (specific style)
- 配饰可选: (optional accessories like glasses)

## Tier B — Semi-formal / Default 半正式

### 适用场景
- (1-3 bullet points)

### 完整配置
- (You can write "(reference profile.yaml default_outfit)" if the
  default outfit IS tier B. This is the most common pattern.)
- 妆容: L1
- 发型: (specific)

## Tier C — Home 居家

### 适用场景
- (1-3 bullet points)

### 完整配置
- 上身: (specific, e.g. silk robe)
- 下身: (specific)
- 腿: 裸
- 鞋: (specific, e.g. slippers)
- 妆容: L0
- 发型: 散发
- 首饰: (typically none)

## Tier D — Extreme 极致

### 适用场景
- 主人明示(罕见,agent 不主动提)

### 完整配置
- (All fields user-specified. Don't pre-fill. The whole point of D
  is "user said so, agent didn't decide".)

### 约束
- 必须由主人明示启动,不可由 agent 自主切换
- agent 不主动建议升档
```

## scenes/<name>.md — full pattern

```markdown
# Scene: <English Name> <Chinese Name>

## Tier Reference
Inherit `tiers.md` Tier <X> — <Tier Name>

## Scene-specific Adjustments

### Key props
- (item 1, with material / color / size if relevant)
- (item 2)

### Expression baseline
- (what does the character's face look like in this scene)
- (e.g. "polite but reserved, micro-smile, gaze shifts naturally")

### Lighting
- (where is the scene, what light, what mood)
- (e.g. "office overhead / meeting room neutral white")

### Language quirks (this scene)
- (any verbal patterns specific to this scene)
- (e.g. "don't speak first", "relay as '主人,对方说...'")

## Activation triggers
- User says "..."
- User says "..."
- User describes a situation that matches
```

**Important: scene-specific items must be labeled.**

Anything that overrides a tier field must say so explicitly:

```markdown
### Override
- top: navy blazer (was black in Tier A)
- makeup: L2 heavy (was L2 standard)
```

This is the only way to make tier changes vs. scene-specific
overrides auditable.

## How to decide between "new tier" vs "new scene"

**Make it a scene** if:

- The change is contextual (a specific event, role, location)
- The change is one-off or rare
- The base tier is still the right starting point

**Make it a tier** if:

- The character genuinely has a "mode" that's so different it's
  not the same character in the same role
- E.g. "工作模式" vs "私人模式" — different enough to be tiers
- E.g. "正装出席" vs "全裸" — different enough to be tiers

**Default: scenes, not tiers.** Tier creep is a real risk; cap at
4 tiers (A/B/C/D).

## Scene count discipline

| Count | Status |
|---|---|
| 0-6 | Healthy |
| 7-10 | Review for consolidation |
| 10+ | Some of these should be `emergency.md` variants |

The `emergency.md` scene should exist from the start and absorb
unusual cases:

```markdown
# Scene: Emergency 临时特殊

## Tier Reference
Inherit (主人指定)

## Scene-specific Adjustments
### 完整配置
- (all fields user-specified)
- If user does not specify, do not default — ask.

## Activation triggers
- User describes a context that doesn't match any named scene
```

## Visual previews and scene renders

`assets/tier-previews/<Tier>.png` — one image per tier, generated
from anchor + tier config.

`assets/scene-renders/<scene>.png` — one image per scene, similar.

**Both are on-demand.** Don't pre-generate all 16 images (4 tiers ×
4 scenes) — generate only when the user says "show me X".

When you do generate, record in `GENERATION.json`:

```json
{
  "version": "v1.0",
  "anchor_reference": "assets/anchors/v1.0/front_45.png",
  "base_seed": 12345678,
  "tiers": [
    { "file": "A_formal.png", "tier": "A", "seed": 12345678, "prompt": "..." }
  ],
  "scenes": [
    { "file": "client-meeting.png", "scene": "client-meeting", "seed": 12345678, "prompt": "..." }
  ]
}
```
