# 分镜字段权威（S3）

与工业 shot contract 对齐。项目可增字段，不可缺下列必填。

## 每镜必填

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | s01… | 镜号 |
| `title` | str | 短标题 |
| `dur` | float | 计划秒；对白镜最终以 `audio_sec` 为准 |
| `shot_size` | ECU/CU/MCU/MS/WS | 景别 |
| `camera` | eye/high/low | 机位高度 |
| `move` | locked/… | 默认 locked |
| `who` | str\|null | 出镜角色 id |
| `cue` | str | 对白原文；无则空 |
| `emotion` | str\|null | 有对白必填 |
| `body` | str | 起始身体状态 |
| `motion` | str | 本镜唯一动作 |
| `talking_head` | bool | 口型特写 |
| `flf2v` | bool | 状态变化首尾帧 |
| `beat` | str | 戏剧节拍 id |
| `because` | str | 因果（接上镜） |
| `want` | str | 表演意图 |
| `power` | rising/falling/even\|null | 对话镜必填 |

## 强烈建议

| 字段 | 说明 |
|---|---|
| `physics` | 本镜物理；无则不要在公共层写脏物理 |
| `audio_sec` | S4 后写入 |
| `line_sec` | 干声纯时长 |
| `pose_control` | openpose/depth；仅姿态错了情节就错的镜 |
| `seeds` | I2V 候选 |

## 提示词块顺序（关键帧 / I2V）

1. LIFE AND PHYSICS（重力、接触、禁字幕）  
2. CAST / WARDROBE / PROP LOCK  
3. ANATOMY LOCK  
4. PLOT BEAT + want（意图）  
5. 景别机位 + 单一动作  
6. FINAL LIGHTING LOCK  

禁止：散文抒情、英文烧词、未点名的额外人物。
