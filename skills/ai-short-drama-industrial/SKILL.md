---
name: ai-short-drama-industrial
description: >-
  Runs an industrial AI vertical short-drama pipeline end-to-end from a
  plot or novel excerpt: dramatic screenplay layer, asset locks, dry-voice
  Animatic, keyframes, Wan I2V, lipsync, SeedVR2, post. Use when the user
  drops 剧情/小说/短剧点子 and wants 全流程, or mentions 红果短剧、工业管线、
  次级剧本、一集跑通. Not for口播长视频 (use Narrative-Video-Pipeline /
  HyperFrames). Project tool locks override brand examples.
---

# AI 短剧工业化全流程

用户丢来**剧情 / 小说摘段 / 一句话点子**时读本 skill，按闸门跑完一集（可多集）。  
权威顺序：Obsidian `40-Learnings/AI-Video-Industrial-Pipeline.md`。  
项目工具映射：工程内 `plans/PIPELINE.md`（有则服从；无则本 skill 默认锁）。

**不要**另起一套 H3 / 可灵 / Flova 产线替换本片已锁引擎。模型每月会换；本 skill 锁的是**顺序、字段、质量门**。

---

## 入口（确认后才烧贵步骤）

1. 建/打开工程目录（例：`./projects/<片名>/`）。
2. 写 `plans/BRIEF.md`：平台（默认红果竖屏 9:16）、集数目标、禁忌、参考片。
3. 判定输入类型：
   - **长篇/网文** → 先跑「改编抽核」（见下）再进 9 阶段
   - **已有分场剧情** → 直接「次级剧本」
   - **已有分镜/成片要修** → 只跑对应阶段 + 闸门，不推倒

每阶段结束：**过质量门 → 用户可扫一眼关键产物 → 再开下一贵步骤**（生图 / GPU / 超分）。

---

## 流水线总览

```
剧情输入
  → S0 改编抽核（小说才需要）
  → S1 次级剧本（场次节拍 + 钩子 + 因果）★ 必做
  → S2 资产锁（人/景/物/画风）
  → S3 分镜投产包（一镜一动作 + 字段齐全）
  → S4 干声 + Animatic（声控画）
  → S5 关键帧（过检才进 I2V）
  → S6 I2V（项目锁引擎；默认 Wan 2.2 fp16）
  → S7 对白镜唇形（LivePortrait 等）
  → S8 QA → 插帧 → 超分（默认 SeedVR2 2K）
  → S9 Foley + LUT + 字幕 + 终编
```

细节模板与检查表：

| 文件 | 何时读 |
|---|---|
| [dramatic-layer.md](dramatic-layer.md) | S0–S1 |
| [gates.md](gates.md) | 每阶段出门前 |
| [acting-camera.md](acting-camera.md) | S1 表演意图、S3 对话镜、S7 |
| [shot-schema.md](shot-schema.md) | S3 字段权威 |
| [provenance.md](provenance.md) | 溯源（吸收了哪些外部 skill） |

---

## S0 · 改编抽核（仅小说/长篇）

吸收 shuohao `novel-outline` 精髓，**不忠实拆原著**：

- 抽出：核心冲突、爽点表、主角组（上限 3 个主视角）、可砍支线
- 爽点间隔 ≤3 集；第 1 集必须有可感知钩子
- 输出：`plans/adapt_outline.md`（人物表 + 分集梗概 + 资产清单草稿）
- **质量门**：见 `gates.md` §S0。不过门不准写分镜。

原创短剧跳过 S0。

---

## S1 · 次级剧本（场次级）★ 防「不像一部剧」

常见踩坑：只有「一镜一动作」表，没有场次欲望与镜间因果 → 成片像幻灯片。

每集写 `plans/script_epXX.md` + 同步进 `storyboard` 前的 `plans/beats_epXX.json`：

每**场**必有：

| 字段 | 含义 |
|---|---|
| `goal` | 本场主角要什么 |
| `obstacle` | 拦什么 |
| `turn` | 场末信息/关系变化 |
| `hook` | 本场是否承载开场钩（EP01 前 3 拍必须有） |

每**镜**在进 S3 前补：

| 字段 | 含义 |
|---|---|
| `beat` | 属于哪一戏剧节拍 |
| `because` | 因上一镜什么才发生 |
| `want` | 角色此刻具体意图（Acting：要什么，不是「很伤心」） |
| `emotion` | 怒斥/冷笑/沉思/泪目/平报/试探/冷/催/淡… |
| `power` | 对话镜权力升/降（驱动仰俯，见 acting-camera） |

**质量门**：`gates.md` §S1 + 可用「红果审稿」口径自审（无聊=罪、第一集生死线）。不过门不准锁资产开分镜。

---

## S2 · 资产锁

出分镜前必须完成：

- 角色：正脸/侧脸/微仰；衣色；识别点；每人独立 `voice_id` 预登记
- 场景：3–5 个主场景空镜底板；同房间桌墙灯不换套
- 道具：整片同一材质
- 画风：固定质量词/负向词

目录习惯：`character_lock/` `style_lock/` `asset_plates/` `plans/CONTINUITY.md` `audio/voice_lock.json`。  
**禁止**拿别的片子的脸。配角也要定妆。

**质量门**：`gates.md` §S2。

---

## S3 · 分镜投产包

场次 → 镜头。硬规则：

- 一镜一动作；对白镜 3–6 秒；长句拆正反打
- 默认机位 `locked`；未写明不许推拉摇
- 对话戏禁止乒乓中景（权力升→微仰+特写；权力降→微俯+反应特写）
- 提示词按字段：主体 / 场景 / 动作 / 台词占位 / 镜头 / 光影 / 物理；**禁止散文堆砌**
- 公共 I2V 只写物理；倒汤/滑纸/撞门只写在发生那一镜
- 状态变化镜标 `flf2v: true`（首尾帧）

字段权威：`shot-schema.md`（对齐工业分镜契约思路）。

输出：`plans/分镜表_epXX.md` + `plans/storyboard_epXX.json`。

**质量门**：`gates.md` §S3。不过门不准开 TTS/GPU。

---

## S4 · 干声 + Animatic

声控画：

1. `voice_lock.json`：一人一 `voice_id`，禁止两角色共晓晓变调
2. 出 `audio/epXX/lines/`；按 `emotion` 只改语速/音高
3. Animatic 时间轴；对白镜写入实测 `audio_sec`
4. **无 `audio_sec` 的对白镜不准开 I2V**

**质量门**：`gates.md` §S4。

---

## S5–S9 · 制作与交付（项目工具锁）

默认（可被 `plans/PIPELINE.md` 覆盖）：

| 阶段 | 默认工具 | 闸门 |
|---|---|---|
| S5 关键帧 | Antigravity `generate_image`（agentapi）；Grok 只补硬伤 | 人/衣/景/道具/五指/无叠脸 |
| S6 I2V | Wan 2.2 I2V-A14B **fp16**；2–3 seed 挑一；同方案 ≤3 轮 | 情节对、重力对；对白镜只「准备开口」 |
| S7 唇形 | LivePortrait（或同等）；喂干声 | 无干声不准驱脸 |
| S8 超分 | 过检后 SeedVR2 → 1080×1920；16→24 运动插帧 | 禁止 lanczos；未过检不准超 |
| S9 后期 | 替换 Animatic 占位；Foley；单 LUT；字幕后期烧 | 禁止循环/冻尾撑时长 |

GPU：服从 `Infrastructure-Preferences`（西北实例关机必须用户同意）。边生成边拉回；pull 用 allowlist + mtime。

---

## 用户一句话怎么跑

用户：「这是剧情，全流程跑。」

Agent：

1. 读本 skill + 项目 `PIPELINE.md`（若有）
2. 写 BRIEF → S0? → **S1 次级剧本** → 停顿请用户确认钩子与场次
3. S2 资产锁 → 确认脸/桌/道具
4. S3 分镜 → 确认后再 S4
5. S4 Animatic 可听过 → 再 S5–S9
6. 每阶段对照 `gates.md` 打勾；失败停在本阶段修，不跳

用户只要「审现有本子」：只跑 S1 质量门 + `gates.md` 红果审稿条。  
用户只要「重做对白镜演技」：读 `acting-camera.md`，改 `want`/`power`，重跑 S5–S7 相关镜。

---

## 明确不做

- 不把外部 `shuohao` / `drama-skills` / H3 skill **整包替换**本管线
- 不跳过 S1 直接分镜（典型翻车根因）
- 不口播长视频套本 skill（走 Narrative / HyperFrames）
- 不擅自关西北 GPU
