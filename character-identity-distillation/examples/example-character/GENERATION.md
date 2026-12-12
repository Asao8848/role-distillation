# 锚点图生成记录 — 示例说明

示例角色**不含锚点图**。图不进库（体积大、且每个人该有自己的），
这里只留一份记录格式，说明真跑第四阶段时该记什么。

## 后端

- Provider：自选（FAL / Grsai / 本地 ComfyUI 都行）
- Model：自选（FLUX.1-dev / SDXL）
- 模式：以 `profile.yaml` 的字段做 T2I，或用已确认的锚点做 I2I

## 六张标准锚点

| 文件 | 内容 |
|---|---|
| front_full.png | 正面全身，中性背景 |
| front_45.png | 45 度，半身 |
| side_90.png | 90 度侧面，全身 |
| back_full.png | 背面全身，能看到发尾 |
| face_closeup.png | 头肩特写 |
| neck_closeup.png | 颈部特写，要能看到标志性细节 |

## 种子纪律

- 六张共用一个 `base_seed`
- 这是「看起来是同一个人」的关键
- 单张只允许 ±100 的微调，且要记进 `GENERATION.json`

## 质量线

由人肉眼验收，不是模型自评。唯一标准：
**陌生人看到六张图，能不能认出是同一个人。**

不达标就整组重跑，不要单张补。

## 落盘约定

- 图放 `assets/anchors/v1.0/`
- 记录放 `assets/anchors/v1.0/GENERATION.json`（含 base_seed / 每张的 seed 和 prompt）
- 任何 baseline / 发色 / 脸型字段改动，都要整组重跑
