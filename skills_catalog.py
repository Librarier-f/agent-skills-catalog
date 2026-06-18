#!/usr/bin/env python3
"""
skills-catalog: Scan local Agent Skills and generate an interactive HTML catalog.

Supports multiple AI Agent platforms (Claude Code, Cursor, Gemini, etc.).
Run: python skills_catalog.py [--lang en|zh]
"""
import json
import re
import sys
from pathlib import Path
from datetime import datetime

from platforms import get_platform_choices, resolve_paths, get_glob_pattern
from i18n import I18n
from categorizer import categorize_skill, build_categories_list
from workflow_inference import infer_workflows

# ── Paths & Themes ───────────────────────────────────────────────────────────
SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR / "output"

THEMES = {
    "default": SCRIPT_DIR / "templates" / "catalog.html",
    "google": SCRIPT_DIR / "templates" / "google-light" / "catalog.html",
    "notion": SCRIPT_DIR / "templates" / "notion-dark" / "catalog.html",
}


# ── CLI argument parsing (minimal, stdlib only) ─────────────────────────────
def parse_args():
    """Parse simple --lang, --platforms, and --theme args."""
    args = {"lang": None, "platforms": None, "theme": None}
    argv = sys.argv[1:]
    i = 0
    while i < len(argv):
        if argv[i] == "--lang" and i + 1 < len(argv):
            args["lang"] = argv[i + 1]
            i += 2
        elif argv[i] == "--platforms" and i + 1 < len(argv):
            args["platforms"] = argv[i + 1]
            i += 2
        elif argv[i] == "--theme" and i + 1 < len(argv):
            args["theme"] = argv[i + 1]
            i += 2
        else:
            i += 1
    return args


# ── Interactive prompts ──────────────────────────────────────────────────────
def prompt_platforms() -> list:
    """
    Interactive platform selection (bilingual).
    Returns list of (platform_key, custom_path_or_None) tuples.
    """
    choices = get_platform_choices()

    print(f"\n  +-- Select Agent Platform(s) / 选择 Agent 平台 ---")
    for idx, (key, name) in enumerate(choices, 1):
        disp_name = name
        if key == "custom":
            disp_name = "Other (custom path) / 其他（自定义路径）"
        print(f"  [{idx}] {disp_name}")
    print(f"  +--------------------------------------------------")

    raw = input(f"  Enter numbers (comma-separated) / 输入编号 (逗号分隔) [1]: ").strip()
    if not raw:
        raw = "1"  # default to first platform

    selected = []
    for part in raw.split(","):
        part = part.strip()
        if not part.isdigit():
            continue
        idx = int(part) - 1
        if 0 <= idx < len(choices):
            key, name = choices[idx]
            if key == "custom":
                custom_path = input(f"  Enter custom path / 输入自定义路径: ").strip()
                if custom_path:
                    selected.append(("custom", custom_path))
            else:
                selected.append((key, None))

    return selected if selected else [("claude_code", None)]


def prompt_language() -> str:
    """Ask user for output language if not specified via CLI."""
    lang = input("\n  Output language / 输出语言 (en/zh) [en]: ").strip().lower()
    return lang if lang in ("en", "zh") else "en"


def prompt_theme(t: I18n) -> str:
    """Interactive theme selection."""
    print(f"\n  +-- {t.get('prompt_select_theme_title')} ---")
    print(f"  [1] {t.get('theme_default')}")
    print(f"  [2] {t.get('theme_google')}")
    print(f"  [3] {t.get('theme_notion')}")
    print(f"  +------------------------------------")
    raw = input(f"  {t.get('prompt_enter_theme')} [1]: ").strip()
    if raw == "2":
        return "google"
    elif raw == "3":
        return "notion"
    return "default"


# ── SKILL.md parser ──────────────────────────────────────────────────────────
def load_translations(lang: str) -> dict:
    """Load the translation dictionary for the given language, if it exists."""
    trans_file = SCRIPT_DIR / f"translations_{lang}.json"
    if trans_file.exists():
        try:
            return json.loads(trans_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def read_skill(path: Path, lang: str = "en", translations: dict | None = None):
    """Extract skill id, description, and raw text from a SKILL.md file.

    When lang="zh", tries (in order):
    1. ``description_zh`` field in SKILL.md frontmatter
    2. Translation from ``translations_zh.json`` dictionary
    3. Falls back to the normal ``description`` field
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    sid = path.parent.name

    # Extract name
    m = re.search(r"^name:\s*(.+)$", text, re.M)
    if m:
        sid = m.group(1).strip().strip('"\'')

    # Helper: extract a YAML-like field value (supports block scalar and inline)
    def _extract_field(field_name: str) -> str:
        """Return the value of *field_name* from frontmatter, or ''."""
        # Block scalar:  description: >-  \n   line1\n   line2
        blk_pat = re.compile(
            rf"^{field_name}:\s*>-?\s*\n((?:[ \t].+\n)+)", re.M
        )
        blk = blk_pat.search(text)
        if blk:
            return re.sub(r"^[ \t]+", "", blk.group(1), flags=re.M).replace("\n", " ").strip()
        # Inline:  description: "some text"  or  description: some text
        m = re.search(rf"^{field_name}:\s*(.+)$", text, re.M)
        if m:
            val = m.group(1).strip().strip('"\'')
            if val not in (">", ">-", "|", "|-"):
                return val
        return ""

    # Always get the English description as baseline
    desc = _extract_field("description")

    # When language is Chinese, try to find a Chinese translation
    if lang == "zh":
        # 1) Try description_zh in SKILL.md frontmatter
        desc_zh = _extract_field("description_zh")
        if desc_zh:
            desc = desc_zh
        # 2) Try translation dictionary
        elif translations and sid in translations:
            desc = translations[sid]

    return sid, desc[:480], text


# ── Scanner ──────────────────────────────────────────────────────────────────
def scan_skills(platform_selections: list, lang: str = "en",
                translations: dict | None = None) -> list:
    """
    Scan skills from all selected platforms.
    Returns list of skill dicts: {name, purpose, cat, source, when}.
    """
    skills = []
    seen_ids = set()

    for platform_key, custom_path in platform_selections:
        resolved = resolve_paths(platform_key, custom_path)
        glob_pattern = get_glob_pattern(platform_key)

        # Get display name for source tag
        from platforms import PLATFORMS
        if platform_key == "custom":
            source_name = "Custom"
        else:
            source_name = PLATFORMS.get(platform_key, {}).get("name", platform_key)

        for label, base_path in resolved:
            for skill_file in sorted(base_path.glob(glob_pattern)):
                sid, desc, raw_text = read_skill(skill_file, lang, translations)

                if sid in seen_ids:
                    continue
                seen_ids.add(sid)

                # Auto-categorize
                cat = categorize_skill(sid, desc, raw_text, label)

                skills.append({
                    "name": sid,
                    "purpose": desc if desc else f"(see SKILL.md)",
                    "cat": cat,
                    "source": source_name,
                    "when": "",  # filled later
                })

    return skills


# ── HTML generation ──────────────────────────────────────────────────────────
def generate_html(skills: list, workflows: list, categories: list,
                  t: I18n, date_str: str, template_path: Path) -> str:
    """Render the HTML template with data."""
    template = template_path.read_text(encoding="utf-8")

    # Build i18n dict for JS
    i18n_js = {
        "all_categories": t.get("all_categories"),
        "when_label": t.get("when_label"),
        "no_results_title": t.get("no_results_title"),
        "no_results_hint": t.get("no_results_hint"),
        "search_results": "",
    }

    # Fill when field
    for s in skills:
        if not s.get("when"):
            s["when"] = t.get("when_fallback", name=s["name"])

    html_lang = "zh-CN" if t.lang == "zh" else "en"
    all_skills_title = f"{t.get('all_categories')} Skills"

    # Replace template placeholders
    replacements = {
        "{html_lang}": html_lang,
        "{page_title}": t.get("page_title"),
        "{header_title}": t.get("header_title"),
        "{header_stat_prefix}": t.get("header_stat_prefix"),
        "{header_stat_suffix}": t.get("header_stat_suffix"),
        "{updated_label}": t.get("updated_label"),
        "{date}": date_str,
        "{search_placeholder}": t.get("search_placeholder"),
        "{search_focus_hint}": t.get("search_focus_hint"),
        "{sidebar_title}": t.get("sidebar_title"),
        "{workflows_title}": t.get("workflows_title"),
        "{workflows_hint}": t.get("workflows_hint"),
        "{all_skills_title}": all_skills_title,
        "{shown_count_prefix}": t.get("shown_count_prefix"),
        "{shown_count_suffix}": t.get("shown_count_suffix"),
        "{sort_label}": t.get("sort_label"),
        "{sort_default}": t.get("sort_default"),
        "{sort_name_asc}": t.get("sort_name_asc"),
        "{sort_name_desc}": t.get("sort_name_desc"),
        "{sort_by_cat}": t.get("sort_by_cat"),
        "{back_btn}": t.get("back_btn"),
        "{footer}": t.get("footer"),
        "{categories_json}": json.dumps(categories, ensure_ascii=False),
        "{skills_json}": json.dumps(skills, ensure_ascii=False),
        "{workflows_json}": json.dumps(workflows, ensure_ascii=False),
        "{i18n_json}": json.dumps(i18n_js, ensure_ascii=False),
    }

    for placeholder, value in replacements.items():
        template = template.replace(placeholder, value)

    return template


# ── Main ─────────────────────────────────────────────────────────────────────
def main():
    args = parse_args()

    # 1. Determine Agent (Platform)
    if args.get("platforms"):
        # Parse --platforms "claude_code,cursor"
        platform_selections = [(p.strip(), None) for p in args["platforms"].split(",")]
    else:
        platform_selections = prompt_platforms()

    # 2. Determine Language
    lang = args.get("lang")
    if not lang:
        lang = prompt_language()
    t = I18n(lang)

    # 3. Determine Page Style / Theme
    theme = args.get("theme")
    if not theme:
        theme = prompt_theme(t)
    
    template_path = THEMES.get(theme, THEMES["default"])

    # 4. Scan
    # Load translation dictionary for the target language
    translations = load_translations(lang)

    print(f"\n  {t.get('prompt_scan_start')}")
    skills = scan_skills(platform_selections, lang, translations)

    # 5. Build categories
    categories = build_categories_list(skills, t)

    # 6. Infer workflows
    installed_names = {s["name"] for s in skills}
    workflows = infer_workflows(installed_names, lang)

    # 7. Generate HTML
    date_str = datetime.now().strftime("%Y-%m-%d")
    html = generate_html(skills, workflows, categories, t, date_str, template_path)

    # 8. Write output
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "skills-catalog.html"
    output_path.write_text(html, encoding="utf-8")

    # 9. Report
    print(f"\n  {'=' * 50}")
    print(f"  [OK] {t.get('header_stat_prefix')} {len(skills)} {t.get('header_stat_suffix')}")
    print(f"  [OK] Theme / 主题: {theme}")
    print()
    for c in categories:
        if c["id"] == "all":
            continue
        if c["count"] > 0:
            print(f"    - {c['name']}: {c['count']}")
    print()
    if workflows:
        wf_label = t.get("workflows_title")
        print(f"  [OK] {len(workflows)} {wf_label}")
    print(f"\n  {t.get('prompt_done')} {output_path}")
    print()


if __name__ == "__main__":
    main()
