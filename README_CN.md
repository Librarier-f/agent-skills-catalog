# skills-catalog

<p align="right">
  <strong>中文</strong> · <a href="README.md">English</a>
</p>

> 🚀 将散落各处的 AI Agent Skills 汇聚成一个惊艳的、可搜索的指令中心 —— 一键扫描 Claude Code、Cursor、Gemini、Codex 等平台，自动生成带智能分类、工作流推荐、多语言界面和精美主题的交互式目录。

**支持平台**：Claude Code · Cursor · Gemini/Antigravity · Codex · Hermes · OpenClaw · 自定义路径

## ✨ 功能特性

- 🔍 **多平台扫描** — 自动发现你使用的任何 AI Agent 平台的 Skills
- 🏷️ **智能分类** — 基于名称、描述和标签自动归类
- ⚡ **工作流推断** — 根据已安装的 skill 组合智能推荐工作流
- 🌐 **国际化** — 支持中文和英文界面
- 🀄 **描述翻译** — 中文输出时自动翻译 skill 描述（通过 `translations_zh.json` 字典）
- 🎨 **精美主题支持** — 支持默认科技暗黑 (Tech Dark)、谷歌活力亮色 (Google Light) 和 Notion/Motion 极简暗黑 (Notion Dark) 主题
- 📦 **单文件输出** — 所有 CSS/JS 内联，直接用浏览器打开

## 📸 预览

![Tech Dark 主题预览](asset/tech_dark.png)

生成的目录支持：
- 侧边栏分类筛选
- 实时搜索
- 多种排序方式
- 工作流推荐标签
- 桌面端与移动端响应式布局

## 🗂️ 项目结构

```
skills-catalog/
├── SKILL.md                  # Skill 定义（供 Agent 集成使用）
├── skills_catalog.py         # 主入口脚本
├── platforms.py              # 平台注册表
├── i18n.py                   # 国际化字符串（UI 标签）
├── categorizer.py            # 智能分类引擎
├── workflow_inference.py     # 工作流推断引擎
├── translations_*.json       # 翻译字典（用户自动生成，已 gitignore）
├── templates/
│   ├── catalog.html          # 默认主题（Tech Dark）
│   ├── google-light/         # 谷歌亮色主题
│   └── notion-dark/          # Notion 暗色主题
├── output/                   # 生成输出（已 gitignore）
├── LICENSE                   # MIT 许可证
├── README.md                 # 英文 README
└── README_CN.md              # 本文件
```

## 🚀 快速开始

### 作为 Agent Skill 使用

将本文件夹复制到你的 Agent Skills 目录，然后说：

```
"整理我的 skill"
"生成 Skills 速查表"
"organize my skills"
```

### 作为独立脚本运行

```bash
# 交互模式 — 会提示选择平台、语言和主题
python skills_catalog.py

# 非交互模式
python skills_catalog.py --lang zh --platforms claude_code,cursor --theme notion
python skills_catalog.py --lang en --platforms gemini --theme google
```

## 📋 支持的平台

| 平台 | 键名 | 默认扫描路径 |
|------|------|-------------|
| Claude Code | `claude_code` | `~/.claude/skills/`、`~/.claude/plugins/` |
| Cursor | `cursor` | `~/.cursor/skills-cursor/` |
| Gemini / Antigravity | `gemini` | `~/.gemini/config/skills/` |
| Codex | `codex` | `~/.codex/skills/` |
| Hermes | `hermes` | `~/.hermes/skills/` |
| OpenClaw | `openclaw` | `~/.openclaw/skills/` |
| 自定义 | `custom` | 用户指定路径 |

## ⚙️ 工作原理

1. **平台选择** — 交互式提示或 `--platforms` 参数
2. **扫描** — 遍历每个平台的 skill 目录，读取 `SKILL.md` 文件
3. **分类** — 通过关键词匹配 + 显式标签自动分配分类
4. **工作流推断** — 将已安装的 skill 与工作流模板进行模式匹配
5. **HTML 生成** — 渲染单文件 HTML，所有数据嵌入其中

## 🀄 翻译字典

生成中文目录时（`--lang zh`），脚本会加载 `translations_zh.json` 来翻译每个 skill 的描述。

**工作优先级**（从高到低）：
1. SKILL.md frontmatter 中的 `description_zh` 字段
2. `translations_zh.json` 字典中的条目
3. 回退到英文 `description` 字段

**自动生成**：翻译字典会在首次使用时自动生成。当你选择中文输出且 `translations_zh.json` 不存在时，Agent 会扫描你本地安装的 skill 并自动创建。该文件已 gitignore，因为每个用户的 skill 安装情况不同。

**手动添加/更新翻译**：编辑 `translations_zh.json`，键为 skill 名称，值为中文描述。

```json
{
  "my-new-skill": "这是一个新 skill 的中文描述。"
}
```

## 🔧 添加新平台

编辑 `platforms.py`，在 `PLATFORMS` 字典中添加条目：

```python
"my_agent": {
    "name": "我的 Agent",
    "paths": [
        {"label": "Skills", "path": "~/.my-agent/skills"},
    ],
    "skill_file": "SKILL.md",
    "glob": "*/SKILL.md",
},
```

## 📄 依赖

- Python 3.8+
- 仅使用标准库（无需 pip install）

## 📝 许可证

[MIT](LICENSE)

## 🤝 贡献

欢迎贡献！以下方向特别需要帮助：

- 添加新平台定义（尚未支持的 Agent 路径）
- 改进分类关键词规则
- 添加新的工作流推断模式
- 更多语言的翻译
- HTML 模板的 UI/UX 改进
