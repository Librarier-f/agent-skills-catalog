# skills-catalog

description: >-
  Scan locally installed Agent Skills across multiple AI platforms (Claude Code, Cursor, Gemini, Codex, etc.)
  and generate an interactive HTML catalog page. This skill is executed by running the `skills_catalog.py` Python script.

## Trigger Conditions / 触发条件

Invoke this skill when the user says any of the following:

- "organize my skills"
- "generate a skills catalog"
- "list my installed skills"
- "create a skills reference page"
- "整理我的 skill"
- "生成 Skills 速查表"
- "把 skill 列表做成 HTML"

## Execution Steps / 执行步骤

### 1. 确认平台 (Confirm Platform)

使用 AskUserQuestion 询问用户要扫描哪个 Agent 平台的 Skills：

- **问题**: "你想扫描哪些 Agent 平台的 Skills？"
- **选项**:
  - `claude_code` — Claude Code
  - `cursor` — Cursor
  - `gemini` — Gemini CLI
  - `codex` — OpenAI Codex CLI
- 支持多选（`multiSelect: true`）

### 2. 确认语言 (Confirm Language)

使用 AskUserQuestion 询问用户输出语言：

- **问题**: "生成的目录页面使用哪种语言？"
- **选项**:
  - `zh` — 中文
  - `en` — English

### 3. 确认主题 (Confirm Theme)

使用 AskUserQuestion 询问用户页面主题风格：

- **问题**: "你想要哪种页面主题风格？"
- **选项**:
  - `default` — Tech Dark（深色科技风）
  - `google` — Google Style（浅色简洁风）
  - `notion` — Notion Style（暗色优雅风）

### 4. 准备翻译字典 (Prepare Translations — 仅 `lang=zh` 时)

当用户选择中文输出时，脚本会自动加载 `translations_zh.json` 翻译字典来翻译每个 Skill 卡片的描述。

**检查字典是否存在：**

```bash
# 检查翻译字典是否存在
ls translations_zh.json
```

- **如果文件已存在** → 直接进入步骤 5。
- **如果文件不存在** → 按以下步骤生成：

**生成翻译字典的流程：**

1. **扫描所有 SKILL.md**，提取每个 skill 的 `name` 和 `description` 字段，生成一个 `{name: description}` 的 JSON 对象。
2. **将所有英文描述翻译为中文**，遵循以下规则：
   - 保留技术术语原文（API、SDK、OKR、A/B test、PR、CI、MCP 等）
   - 保留品牌名原文（Claude、Cursor、Gemini、Notion、Figma 等）
   - 已经是中文的描述保持不变
   - 每条描述控制在 1-2 句话，简洁明了
3. **写入 `translations_zh.json`**，格式为 `{skill-name: "中文描述", ...}`。

> **注意**：`translations_zh.json` 是项目的持久化文件，生成一次后会一直存在。后续新增 skill 时，只需往该文件追加新条目即可，无需重新生成全部内容。

当用户选择英文输出（`lang=en`）时，跳过此步骤，直接使用 SKILL.md 中的英文描述。

### 5. 运行脚本 (Run Script)

收集完参数（及翻译字典准备就绪）后，以非交互模式运行脚本：

```bash
python skills_catalog.py --platforms <platforms> --lang <lang> --theme <theme>
```

例如：
```bash
python skills_catalog.py --platforms claude_code,cursor --lang zh --theme notion
```

脚本内部会自动：
- 加载 `translations_{lang}.json`（如果存在）
- 对每个 skill，优先读取 SKILL.md 中的 `description_zh` 字段；若无则查翻译字典；若仍无则使用英文 `description`

### 6. 验证与报告 (Verify and Report)

脚本运行成功后：
1. 确认 HTML 文件已生成在 `output/skills-catalog.html`。
2. 向用户展示生成摘要：skill 总数、各分类数量、使用主题、中文描述覆盖率（如适用）。

## Parameters

| Parameter     | Description                                                          | Default |
|---------------|----------------------------------------------------------------------|---------|
| `--lang`      | Output language: `en` or `zh`                                        | `en`    |
| `--platforms`  | Comma-separated platform keys (e.g. `claude_code,cursor`)            | (interactive) |
| `--theme`     | Output theme template: `default` (Tech Dark), `google` (Light), `notion` (Dark) | (interactive) |

## Files / 文件说明

| File | Description |
|------|-------------|
| `skills_catalog.py` | 主脚本，负责扫描、分类、生成 HTML |
| `translations_zh.json` | 中文翻译字典，`{skill-name: "中文描述"}` 格式。`lang=zh` 时自动加载 |
| `platforms.py` | 平台路径解析 |
| `i18n.py` | UI 界面字符串的中英文翻译 |
| `categorizer.py` | Skill 自动分类逻辑 |
| `workflow_inference.py` | 常用工作流推断 |
| `templates/` | HTML 模板（default / google / notion） |

## Dependencies

- Python 3.8+
- Standard library only: `json`, `re`, `pathlib`, `sys`, `datetime`
