# 次级剧本层（S0–S1）

解决：「分镜很满，但看起来不像一部剧」。

---

## 与投产分镜的关系

| 层 | 文件 | 回答的问题 |
|---|---|---|
| 改编大纲 | `plans/adapt_outline.md` | 这书/点子改编成什么短剧 |
| **次级剧本** | `plans/script_epXX.md` + `beats_epXX.json` | 每场谁要什么、钩在哪、镜间为何发生 |
| 投产分镜 | `storyboard_epXX.json` | AI 怎么画、几秒、什么机位 |

禁止：只有第三层。

---

## `script_epXX.md` 模板

```markdown
# EPXX · <集标题>

**钩子（前 3 拍）:** <一句话>
**本集兑现:** <观众离开前感到什么变了>
**禁忌:** <平台/题材>

## 场 A · <地点> · <时刻>
- goal: 
- obstacle: 
- turn: 
- 情绪弧: 

### 节拍
1. beat_id · 画面信息 · 人物 want
2. ...

### 对白（含 emotion）
- 角色（emotion）: 「…」
```

---

## `beats_epXX.json` 最小结构

```json
{
  "episode": "ep01",
  "hook_by_beat": 3,
  "scenes": [
    {
      "id": "A",
      "place": "夜班大厅",
      "goal": "主角要办手续并引起注意",
      "obstacle": "许照不敢认",
      "turn": "号码纸上的烫伤被看见",
      "shots": ["s01", "s02"]
    }
  ],
  "shots": [
    {
      "id": "s01",
      "scene": "A",
      "beat": "establish_empty_hall",
      "because": "cold_open",
      "want": "环境先建立无人监视感",
      "emotion": null,
      "power": null
    },
    {
      "id": "s06",
      "scene": "A",
      "beat": "name_claim",
      "because": "s05_she_stopped_at_window",
      "want": "用登记程序逼对方回应",
      "emotion": "平报",
      "power": "rising"
    }
  ]
}
```

进 S3 时把 `because` / `want` / `emotion` / `power` / `beat` 合并进 `storyboard_*.json`。

---

## 改编抽核口诀（S0）

1. 先抽核（冲突+人物欲望），再拆集  
2. 人物压档；支线能砍就砍  
3. 爽点按集表排，不要等「后面自然有」  
4. 第 1 集钩子写进大纲，不写「气氛很好」

---

## 红果审稿自问（S1 出门）

1. 前 10 秒有没有让人停下滑动？  
2. 本集有没有一次小兑现（信息/关系/危险）？  
3. 对白能否删半句仍懂？能则删。  
4. 人物是否在「要一件具体的事」，还是在展览情绪？  
5. 若只看字幕，场次因果是否成立？
