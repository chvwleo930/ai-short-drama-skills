# AI Short Drama Industrial Pipeline & Agent Skills

[中文](#中文说明) | [English](#english)

---

## 中文说明

面向 AI 竖屏短剧与精品对白成片的 **9 阶段工业化制作规范、Agent Skills 与分镜 JSON 质检工具链**，兼容 Claude Code、Codex、Cursor 等主流 Agent 平台。

### 仓库结构
- `skills/ai-short-drama-industrial/`：9 阶段工业化短剧制作全流程 Skill（戏剧层拆解、资产锁定、音频先行、表演与运镜、分镜 Schema、硬质量门与溯源记录）。
- `skills/drama-craft-bridge/`：跨阶段交接桥接 Skill（故事开发 → 分集剧本 → 视觉连续性 → 导演分镜 → 生成实验）。
- `scripts/validate_shots.py`：零依赖 Python CLI 分镜质检工具，校验分镜 JSON 的必填字段、镜头时长、角色连续性锚点、对白音频绑定与状态流转。
- `examples/sample-shots.json`：标准分镜清单示例。

### 快速使用分镜质检 CLI

```bash
python3 scripts/validate_shots.py examples/sample-shots.json
```

### 安装为 Agent Skill
将 `skills/ai-short-drama-industrial` 或 `skills/drama-craft-bridge` 复制到你的 Agent Skills 目录（例如 `~/.claude/skills/`、`~/.cursor/skills/` 或 `~/.codex/skills/`）即可启用。

---

## English

A 9-stage industrial production workflow, Agent Skills suite, and JSON shot-sheet validator for AI vertical short dramas and dialogue-driven narrative videos.

### What's Included
- **`skills/ai-short-drama-industrial`**: End-to-end 9-stage short-drama production skill covering dramatic breakdown, asset locking, audio-first timing, acting/camera grammar, shot schema, and quality gates.
- **`skills/drama-craft-bridge`**: Cross-stage handoff skill bridging story development, scripts, visual continuity, and director storyboards.
- **`scripts/validate_shots.py`**: Zero-dependency Python CLI validator for checking shot manifests against production quality gates.

### Validate a Shot Sheet
```bash
python3 scripts/validate_shots.py examples/sample-shots.json
```

### License
MIT License — see [LICENSE](./LICENSE).
