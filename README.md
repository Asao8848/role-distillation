# character-distillation

把一个角色拆成**可复用、可校验、可长期沿用**的档案。
让 AI 每次出场都是同一个人 —— 不是靠运气，是靠一份写死的档。

> 想让 AI 扮演一个固定的人（自己的数字分身、小说角色、长期陪伴的
> 助手人格）？最烦的是：今天写得挺好，换个会话就变样了，过两周连
> 身高都报错了。这个技能就是解决这个的。

---

## 它解决什么

| 痛点 | 这份档案怎么管 |
|---|---|
| 每次会话人物长相不一样 | 外观数值写死在一份 `profile.yaml` 里，谁都只能引用 |
| 说话语气飘 | 人格层和行为准则分开，各管各的 |
| 穿什么、在哪、什么状态全靠临场编 | 档位（tiers）+ 场景（scenes）预先定义 |
| 改了一个数字，别处没跟上 | `validate-profile.py` 跑一遍就知道 |

---

## 四阶段，每阶段产出什么

| 阶段 | 做什么 | 产出 | 谁决定 |
|---|---|---|---|
| 1. 文本档 | 把外观、妆容、着装用中文写成人能读的 | `profile.md` | 你和 AI 一起定 |
| 2. 结构化档 | 同一套事实写成机器能校验的 | `profile.yaml` + `schema.yaml` + `CHANGELOG.md` | 你签核 |
| 3. 视觉锚点 | 生成 6 张标准图，锁住「是同一个人」 | `assets/anchors/v1.0/` | 你肉眼验收 |
| 4. 档位与场景 | 定义 A/B/C 档和常用场景卡 | `tiers.md` + `scenes/*.md` | 你定方向 |

两个关键约定：

- **图不进文本档。** 照片只用来生成锚点，文本档里一个数字都不许猜。
- **`profile.yaml` 锁了才算数。** 锁定后改它要你明确解锁，防止 AI 自己悄悄改人设。

---

## 五分钟上手

```bash
# 1. 复制模板
cp -r templates my-character

# 2. 填 profile.md（人读的）和 profile.yaml（机器读的）
#    不知道填什么，先照抄 examples/example-character 的格式

# 3. 校验
python character-identity-distillation/scripts/validate-profile.py my-character

# 4. 通过后，把 tiers.md 和 scenes/ 补上
```

跑通的标准就一句话：`validate-profile.py` 输出 `OK`。

---

## 先看示例

[`examples/example-character/`](./character-identity-distillation/examples/example-character)
是一个跑完四阶段的**完整成品**（角色「周听澜」，纯虚构）：

- `profile.md`、`profile.yaml`（已 locked）
- `tiers.md`：A 正装 / B 半正式 / C 居家 / D 极致
- `scenes/client-meeting.md`：场景卡怎么写
- `GENERATION.md`：锚点图记录格式（示例不含图）

不知道怎么写，就对照它抄结构。

---

## 目录

```
character-identity-distillation/
├── SKILL.md              方法论全文（四阶段 + 常见坑）
├── templates/            空模板，复制出来就是你的
│   ├── profile.md / profile.yaml / schema.yaml
│   ├── tiers.md / scenes/client-meeting.md
│   └── CHANGELOG.md / GENERATION.md
├── examples/example-character/    跑完的成品，照着抄
├── references/           补充材料（坑、案例、视觉指引）
└── scripts/
    ├── validate-profile.py        校验 profile.yaml
    └── diff-anchors.sh            查锚点图有没有漂
```

---

## 脚本

| 命令 | 用途 |
|---|---|
| `python scripts/validate-profile.py <目录>` | 按 schema 校验；通过输出 `OK` |
| `bash scripts/diff-anchors.sh <目录>` | 对比锚点图版本，报漂移 |

依赖：Python 3 + `pyyaml`。

---

## 边界

- 它**只**管这个角色是什么样 —— 不管怎么做事、说什么话、红线在哪。那些是人格层的事。
- 它不替你决定角色该长什么样。数值是你给的，AI 只负责写成结构、查冲突、提醒你漏了哪项。
- 示例角色是虚构的，不要拿它当真人引用。
