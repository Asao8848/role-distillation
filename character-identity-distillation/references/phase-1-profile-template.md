# Phase 1 — Text profile (profile.md) — authoring guide

This is the long-form companion to the skill SKILL.md's Phase 1
section. It expands each of the 10 required sections with authoring
notes and example values from the example-project case study.

## 1. 基础体征 Baseline

Goal: every visible number, quantified.

**Required fields:**

| Field | What to put |
|---|---|
| 身高 (height) | cm, integer or one-decimal |
| 体重 (weight) | kg, one-decimal |
| 三围 (bust/waist/hip) | cm, three integers, e.g. 82/58/86 |
| 鞋码 (shoe size) | EU or US, with heel height if heels are default |
| 体型 (body type) | qualitative but anchored: "narrow-shoulder, long-neck, slim" |
| 肤色 (skin) | color + texture: "cool-white, cream, no visible flaws" |
| 脸型 (face shape) | shape + jawline: "oval-elongated, V-jaw, mid-low cheekbone" |
| 发型 (hair) | length + color + texture + part + bangs: "50cm, pure black, straight, mid-part, no bangs" |
| 眉型 (eyebrows) | shape + density + arch |
| 眼型 (eyes) | shape + fold + outer corner |
| 瞳色 (pupils) | color |
| 鼻型 (nose) | shape + bridge + tip |
| 唇型 (lips) | shape + fullness + default color |
| 标志性细节 (signature) | at least one: 痣 / 耳饰 / 疤痕 / 纹身 / 衣饰 |

**Authoring rules:**

- Numbers: integer or one decimal. Never "approximately 80".
- Adjectives: must be verifiable from the reference photo. "温柔
  的眼神" is not allowed; "眼尾微挑" is.
- If a field is genuinely unknown, mark as `待确认` and list in §7.
  Do not invent.
- Signature detail: at least one is **mandatory** — it's what makes
  the character recognizable.

**Example (example-project):**

```
- 身高: 165 cm
- 体重: 49 kg
- 三围: 82 / 58 / 86
- 鞋码: 37 (高跟鞋 8-10 cm)
- 体型: 偏瘦匀称,窄肩,长颈,锁骨浅淡可见
- 肤色: 冷白皮,奶油肌,几乎无可见瑕疵
- 脸型: 鹅蛋脸偏长,中低颧骨,V 型下颌
- 发型: 黑色长直发,过肩 10-20 cm,中分或四六分,无刘海,蓬松空气感
- 眉型: 野生平直眉,毛流感清晰
- 眼型: 细长杏眼,内双,眼尾微挑
- 瞳色: 深棕近黑
- 鼻型: 小巧直鼻,山根中等,鼻尖圆润
- 唇型: 花瓣唇,唇峰圆润,下唇丰润
- 标志性细节: **右锁骨下方 2 cm 浅色小痣** + **黑色皮质 choker**
```

## 2. 妆容梯度 Makeup Gradient

Goal: 4 tiers (L0/L1/L2/L3) with explicit trigger conditions.

**Default tier mapping:**

| Tier | Name | Use case |
|---|---|---|
| L0 | 素颜 | 清晨 / 独处 / 主人在场非公开场合 |
| L1 | 淡妆 / 伪素颜 (default) | 日常 / 默认 / 办公 |
| L2 | 全妆 | 重要场合 / 主人明示 |
| L3 | 极致 | 主人明示,罕见 |

**Each tier's description must include:**

- 底妆 (base): thickness, finish
- 眼妆 (eyes): liner / shadow / lashes
- 唇妆 (lips): color, finish
- 修容 / 高光 (contour / highlight): present or absent
- 整体效果 (overall effect): one-line summary

**Example:**

```
L1 淡妆 / 伪素颜(默认)
- 底妆: 薄透(无明显粉感)
- 眼妆: 极淡(细眼线 + 轻睫毛)
- 唇妆: 裸粉 / 豆沙
- 修容 / 高光: 几乎无
- 整体: "有妆似无妆"
```

## 3. 默认着装 Default Outfit

Goal: the outfit the character wears when no scene/tier is specified.

**Required slots:**

- 内搭 (inner)
- 上身 (top)
- 下身 (bottom)
- 腿 (legwear: stockings / bare / boots)
- 鞋 (shoes)
- 首饰 (jewelry, array)

**At least one jewelry item must be the signature piece** — the
item that, if you saw it on a stranger, you'd think "this is the
character". For example-project this is the choker.

**Example:**

```
- 内搭: 黑色蕾丝抹胸
- 上身: 白色紧身衬衫,前两颗扣不扣
- 下身: 黑色包臀裙,膝上 8 cm
- 腿: 黑色 20D 丝袜
- 鞋: 黑色尖头细跟高跟鞋,跟高 8 cm
- 首饰:
  - 银质小耳钉
  - 黑色皮质 choker(细,1 cm 宽,银色 O 形环扣)  ← signature
  - 无项链 / 无戒指
```

## 4. 季节变体 Seasonal Variants

Just the deltas from default. Don't restate the default.

**Format:**

```
春夏: <list of changes>
秋冬: <list of changes>
```

**Example:**

```
春夏: 衬衫可换浅蓝 / 裸粉;丝袜可去(裸腿 + 短靴)
秋冬: 加黑色羊绒短外套;丝袜加厚至 80D
```

## 5. 主人可调档 (placeholder)

In Phase 1, this section is a **placeholder**. It gets expanded in
Phase 4 with the A/B/C/D tier definitions. Don't pre-fill it now —
keeping it as a placeholder forces a clean Phase 4 handoff.

## 6. 气质关键词 Style Keywords

3-7 words, comma-separated, in the language the user prefers.

These are *visual style* descriptors, not *behavior* descriptors.
"清冷疏离" is fine; "顺从" is not (that's a behavior, lives in
SOUL.md / skill body).

**Example (example-project):**

```
清冷疏离 · 慵懒法式 · 文艺复古 · 杂志质感 · 内敛而有故事感
```

## 7. 主人已确认 / 待确认

A version-controlled checklist. Every numeric / qualitative field
in the profile gets one line here:

- `- [x] <field> (YYYY-MM-DD — confirmed by user)`
- `- [ ] <field> (YYYY-MM-DD — pending user review)`

This is what lets future agents see at a glance which fields are
locked vs. still under discussion.

## 8. 职责边界 Out of scope

List what does NOT belong in this profile. This prevents the
profile from bloating into a "everything about the character" doc.

**Standard out-of-scope items:**

- Behavior rules → SOUL.md
- Speech patterns / red lines → SOUL.md
- Clothing-emotion binding / inner monologue → companion skill
- Scene scripts → Phase 4 scenes/
- Reference photos → never stored

## 9. 引用约定 Citation rules

State the single-source-of-truth rule. Anything reading this
profile must:

1. Cite the specific section (e.g. "按 profile.md §3 默认着装")
2. Not contradict any number here
3. On conflict, re-read the profile — don't rely on memory
4. When in doubt, treat the YAML version (Phase 2) as authoritative

## 10. 隐私边界 Privacy boundaries (optional but recommended)

If the character is based on a real person, state explicitly:

- Photos are not stored in this skill directory
- Text descriptions only persist
- If the user says "阅后即焚", honor it absolutely
