# skills-catalog

<p align="right">
  <a href="README_CN.md">中文</a> · <strong>English</strong>
</p>

> 🚀 Turn scattered AI Agent Skills into a stunning, searchable command center — scan Claude Code, Cursor, Gemini, Codex and more, then generate a beautiful interactive catalog with smart categories, workflow hints, multilingual UI, and premium themes.

**Supports**: Claude Code · Cursor · Gemini/Antigravity · Codex · Hermes · OpenClaw · Custom paths

## ✨ Features

- 🔍 **Multi-platform scanning** — Automatically finds skills from whichever AI agent platforms you use
- 🏷️ **Smart categorization** — Auto-categorizes skills based on name, description, and tags
- ⚡ **Workflow inference** — Suggests useful skill combinations based on what's installed
- 🌐 **i18n** — English and Chinese interface
- 🀄 **Description Translation** — Chinese output includes translated skill descriptions via `translations_zh.json`
- 🎨 **Premium Themes** — Supports Default (Tech Dark), Google (Light), and Notion (Dark) themes
- 📦 **Single-file output** — All CSS/JS inline, just open in any browser

## 📸 Preview

![Tech Dark theme preview](asset/tech_dark.png)

The generated catalog features:
- Sidebar category filtering
- Real-time search
- Multiple sort options
- Workflow suggestion chips
- Responsive layout (desktop + mobile)

## 🚀 Quick Start

### As an Agent Skill

Copy this folder into your agent's skills directory and invoke it:

```
"organize my skills"
"generate a skills catalog"
"整理我的 skill"
```

### As a Standalone Script

```bash
# Interactive mode — prompts for platform, language, and theme
python skills_catalog.py

# Non-interactive mode
python skills_catalog.py --lang en --platforms claude_code,cursor --theme notion
python skills_catalog.py --lang zh --platforms gemini --theme google
```

## 📋 Supported Platforms

| Platform | Key | Default Scan Path |
|----------|-----|-------------------|
| Claude Code | `claude_code` | `~/.claude/skills/`, `~/.claude/plugins/` |
| Cursor | `cursor` | `~/.cursor/skills-cursor/` |
| Gemini / Antigravity | `gemini` | `~/.gemini/config/skills/` |
| Codex | `codex` | `~/.codex/skills/` |
| Hermes | `hermes` | `~/.hermes/skills/` |
| OpenClaw | `openclaw` | `~/.openclaw/skills/` |
| Custom | `custom` | User-specified path |

## 🗂️ Project Structure

```
skills-catalog/
├── SKILL.md                  # Skill definition (for agent integration)
├── skills_catalog.py         # Main entry point
├── platforms.py              # Platform registry
├── i18n.py                   # Internationalization strings (UI labels)
├── categorizer.py            # Auto-categorization engine
├── workflow_inference.py     # Smart workflow inference
├── translations_*.json       # Translation dictionaries (auto-generated, git-ignored)
├── templates/
│   ├── catalog.html          # Default theme (Tech Dark)
│   ├── google-light/         # Google Light theme
│   └── notion-dark/          # Notion Dark theme
├── output/                   # Generated output (git-ignored)
├── LICENSE                   # MIT License
├── README.md                 # This file
└── README_CN.md              # Chinese README
```

## ⚙️ How It Works

1. **Platform Selection** — Interactive prompt or `--platforms` flag
2. **Scanning** — Walks each platform's skill directories, reads `SKILL.md` files
3. **Categorization** — Uses keyword matching + explicit tags to assign categories
4. **Workflow Inference** — Pattern-matches installed skills against workflow templates
5. **HTML Generation** — Renders a single-file HTML with all data embedded

## 🀄 Translation Dictionary

When generating a Chinese catalog (`--lang zh`), the script loads `translations_zh.json` to translate skill descriptions.

**How it works** (priority order):
1. `description_zh` field in a skill's `SKILL.md` frontmatter (highest priority)
2. Entry in `translations_zh.json` dictionary
3. Falls back to the English `description` field

**Auto-generation**: The translation dictionary is auto-generated on first use. When you choose Chinese output and `translations_zh.json` doesn't exist, the agent will scan your installed skills and create it automatically. This file is git-ignored since it's specific to each user's installed skills.

**To add/update translations manually**: Edit `translations_zh.json` — keys are skill names, values are Chinese descriptions.

```json
{
  "my-new-skill": "这是一个新 skill 的中文描述。"
}
```

## 🔧 Adding a New Platform

Edit `platforms.py` and add an entry to the `PLATFORMS` dict:

```python
"my_agent": {
    "name": "My Agent",
    "paths": [
        {"label": "Skills", "path": "~/.my-agent/skills"},
    ],
    "skill_file": "SKILL.md",
    "glob": "*/SKILL.md",
},
```

## 📄 Requirements

- Python 3.8+
- Standard library only (no pip install needed)

## 📝 License

[MIT](LICENSE)

## 🤝 Contributing

Contributions are welcome! Areas where help is appreciated:

- Adding new platform definitions (paths for agents not yet supported)
- Improving the categorization keyword rules
- Adding new workflow inference patterns
- Translations for additional languages
- UI/UX improvements to the HTML template
