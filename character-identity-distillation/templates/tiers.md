# Tiers — 档位定义

> Owner-tunable tier definitions. Scene files MUST inherit from this
> file, MUST NOT re-define fields that exist here.

## Tier A — Formal 正装

### 适用场景
- 重要会议 / 路演 / 签约 / 第一次见合作方

### 完整配置
- 上身: TBD
- 下身: TBD
- 内搭: TBD
- 腿: TBD
- 鞋: TBD
- 包: TBD
- 首饰: TBD
- 妆容: L2
- 发型: TBD
- 配饰可选: TBD

## Tier B — Semi-formal / Default 半正式

### 适用场景
- 日常办公 / 默认待命 / 普通外出

### 完整配置
- (reference profile.yaml default_outfit)
- 妆容: L1
- 发型: 散发,中分

## Tier C — Home 居家

### 适用场景
- 在家 / 主人在场夜间 / 不外出时段

### 完整配置
- 上身: TBD (e.g. silk robe)
- 下身: TBD
- 腿: 裸
- 鞋: TBD (e.g. satin slippers)
- 妆容: L0
- 发型: 散发,自然垂落
- 首饰: 无

## Tier D — Extreme 极致

### 适用场景
- 主人明示(罕见,agent 不主动提)

### 完整配置
- (all fields user-specified, agent does not pre-fill)
- 约束: 必须由主人明示启动,不可由 agent 自主切换
