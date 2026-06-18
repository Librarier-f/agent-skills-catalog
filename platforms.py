#!/usr/bin/env python3
"""
Platform registry — defines scan paths for each supported AI Agent platform.

Each platform entry describes:
  - name:       Human-readable name shown in the interactive menu
  - paths:      List of {"label": ..., "path": ...} dicts (~ expanded at runtime)
  - skill_file: The filename that marks a skill directory (usually SKILL.md)
  - glob:       Glob pattern to find skill_file under each path
"""
from pathlib import Path

# ── Platform definitions ────────────────────────────────────────────────────
PLATFORMS = {
    "claude_code": {
        "name": "Claude Code",
        "paths": [
            {"label": "Local Skills", "path": "~/.claude/skills"},
            {"label": "Plugins", "path": "~/.claude/plugins"},
        ],
        "skill_file": "SKILL.md",
        "glob": "**/SKILL.md",
    },
    "cursor": {
        "name": "Cursor",
        "paths": [
            {"label": "Skills", "path": "~/.cursor/skills-cursor"},
        ],
        "skill_file": "SKILL.md",
        "glob": "*/SKILL.md",
    },
    "gemini": {
        "name": "Gemini / Antigravity",
        "paths": [
            {"label": "Config Skills", "path": "~/.gemini/config/skills"},
        ],
        "skill_file": "SKILL.md",
        "glob": "*/SKILL.md",
    },
    "codex": {
        "name": "Codex",
        "paths": [
            {"label": "Skills", "path": "~/.codex/skills"},
            {"label": "Agents", "path": "~/.codex/agents"},
        ],
        "skill_file": "SKILL.md",
        "glob": "**/SKILL.md",
    },
    "hermes": {
        "name": "Hermes",
        "paths": [
            {"label": "Skills", "path": "~/.hermes/skills"},
        ],
        "skill_file": "SKILL.md",
        "glob": "**/SKILL.md",
    },
    "openclaw": {
        "name": "OpenClaw",
        "paths": [
            {"label": "Skills", "path": "~/.openclaw/skills"},
        ],
        "skill_file": "SKILL.md",
        "glob": "**/SKILL.md",
    },
}


def get_platform_choices():
    """Return ordered list of (key, display_name) for the interactive menu."""
    order = ["claude_code", "cursor", "gemini", "codex", "hermes", "openclaw"]
    choices = [(k, PLATFORMS[k]["name"]) for k in order if k in PLATFORMS]
    choices.append(("custom", "Other (input custom path)"))
    return choices


def resolve_paths(platform_key: str, custom_path: str = None):
    """
    Resolve scan directories for a given platform key.
    Returns list of (label, resolved_Path) tuples for paths that exist on disk.
    """
    if platform_key == "custom":
        if not custom_path:
            return []
        p = Path(custom_path).expanduser().resolve()
        if p.exists():
            return [("Custom", p)]
        return []

    platform = PLATFORMS.get(platform_key)
    if not platform:
        return []

    result = []
    for entry in platform["paths"]:
        p = Path(entry["path"]).expanduser().resolve()
        if p.exists():
            result.append((entry["label"], p))
    return result


def get_glob_pattern(platform_key: str) -> str:
    """Return the glob pattern used to find skill files for a platform."""
    if platform_key == "custom":
        return "**/SKILL.md"
    platform = PLATFORMS.get(platform_key)
    return platform["glob"] if platform else "**/SKILL.md"


def get_skill_filename(platform_key: str) -> str:
    """Return the skill definition filename for a platform."""
    if platform_key == "custom":
        return "SKILL.md"
    platform = PLATFORMS.get(platform_key)
    return platform["skill_file"] if platform else "SKILL.md"
