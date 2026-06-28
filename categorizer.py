#!/usr/bin/env python3
"""
Automatic skill categorization engine.

Assigns a category to each skill based on:
  1. Explicit tags/categories in SKILL.md (if present)
  2. Keyword matching on skill name + description
  3. Source directory path hints
  4. Fallback to "general"

Categories are generic and platform-agnostic.
"""
import re

# ── Category definitions ────────────────────────────────────────────────────
# Each category has: id, i18n key (maps to i18n.py), and a default color.
CATEGORY_DEFS = [
    {"id": "development",    "i18n_key": "cat_development",    "color": "#5a9e6e"},
    {"id": "design",         "i18n_key": "cat_design",         "color": "#ae6f8b"},
    {"id": "documentation",  "i18n_key": "cat_documentation",  "color": "#b8944a"},
    {"id": "research",       "i18n_key": "cat_research",       "color": "#4a8e9e"},
    {"id": "deployment",     "i18n_key": "cat_deployment",     "color": "#5e8cad"},
    {"id": "workflow",       "i18n_key": "cat_workflow",       "color": "#4a9e9e"},
    {"id": "meta",           "i18n_key": "cat_meta",           "color": "#8b6fae"},
    {"id": "content",        "i18n_key": "cat_content",        "color": "#8e9e4a"},
    {"id": "education",      "i18n_key": "cat_education",      "color": "#9e8e4a"},
    {"id": "data",           "i18n_key": "cat_data",           "color": "#7a8e9e"},
    {"id": "general",        "i18n_key": "cat_general",        "color": "#ae7e4a"},
]

# ── Keyword → category mapping ─────────────────────────────────────────────
# Keywords are matched against (skill_name + " " + description).lower()
KEYWORD_RULES = [
    # Development & Testing
    {
        "cat": "development",
        "keywords": [
            "debug", "debugger", "debugging", "diagnose", "test", "tdd",
            "test-driven", "lint", "ci", "code-review", "code-reviewer",
            "reviewer", "fullstack", "mcp-builder", "python-expert",
            "systematic-debug", "webapp-testing", "gh-address",
        ],
    },
    # Design & Frontend
    {
        "cat": "design",
        "keywords": [
            "design", "figma", "ui-ux", "ux-design", "frontend-design",
            "brand-design", "brand-guideline", "theme", "canvas-design",
            "algorithmic-art", "art", "hatch-pet", "pet", "gif-creator",
            "gif", "ppt-master", "svg",
        ],
    },
    # Documentation & Office
    {
        "cat": "documentation",
        "keywords": [
            "doc", "docx", "pdf", "pptx", "xlsx", "xmind", "office",
            "word", "excel", "powerpoint", "spreadsheet", "mindmap",
            "doc-coauthoring",
        ],
    },
    # Research & Crawling
    {
        "cat": "research",
        "keywords": [
            "crawl", "scrape", "firecrawl", "search", "research",
            "deep-research", "fact-check", "find-docs", "context7",
            "spider", "xquik", "x-twitter-scraper", "twitter",
            "social-media", "social data", "tweet search",
        ],
    },
    # Deployment & API
    {
        "cat": "deployment",
        "keywords": [
            "deploy", "api", "server", "edgeone", "hosting", "publish",
            "release", "claude-api", "sdk",
        ],
    },
    # Workflow & Automation
    {
        "cat": "workflow",
        "keywords": [
            "workflow", "pipeline", "ci-cd", "automation", "loop",
            "cron", "schedule", "dispatching", "parallel", "subagent",
            "worktree", "git-worktree", "babysit", "verification",
            "finishing-branch",
        ],
    },
    # Meta & Agent Skills
    {
        "cat": "meta",
        "keywords": [
            "skill-creator", "write-skill", "writing-skill", "find-skill",
            "brainstorm", "planning", "writing-plan", "prototype",
            "handoff", "grill", "triage", "improve-codebase",
            "zoom-out", "caveman", "template-skill", "setup-",
            "using-superpowers", "migrate-to-skills", "create-hook",
            "create-rule", "create-skill", "create-subagent",
            "statusline", "update-cli", "update-cursor", "shell",
            "split-to-pr", "skills-catalog",
        ],
    },
    # Writing & Content
    {
        "cat": "content",
        "keywords": [
            "content", "writer", "writing", "editor", "email",
            "drafter", "comms", "meeting-note", "technical-writer",
            "internal-comms", "strategy", "decision", "planner",
            "sprint-planner", "visualization",
        ],
    },
    # Education & Learning
    {
        "cat": "education",
        "keywords": [
            "course", "edu", "learn", "teaching", "interview",
            "english", "daily-english", "tutorial",
        ],
    },
    # Data & Analytics
    {
        "cat": "data",
        "keywords": [
            "data-analy", "sql", "a/b-test", "ab-test", "cohort",
            "metrics", "dashboard", "analyst", "bigquery", "database",
        ],
    },
]


def _extract_tags_from_skill_md(text: str) -> list:
    """
    Try to extract explicit tags from SKILL.md content.
    Supports formats:
      tags: [tag1, tag2, tag3]
      tags:
        - tag1
        - tag2
      categories: [cat1, cat2]
    """
    tags = []

    # Inline list: tags: [tag1, tag2]
    m = re.search(r'^(?:tags|categories|category)\s*:\s*\[([^\]]+)\]', text, re.M | re.I)
    if m:
        raw = m.group(1)
        tags.extend(t.strip().strip('"\'') for t in raw.split(',') if t.strip())
        return tags

    # YAML list: tags:\n  - tag1\n  - tag2
    m = re.search(r'^(?:tags|categories)\s*:\s*\n((?:\s*-\s*.+\n)+)', text, re.M | re.I)
    if m:
        for line in m.group(1).strip().splitlines():
            val = line.strip().lstrip('-').strip().strip('"\'')
            if val:
                tags.append(val)
        return tags

    # Single value: category: design
    m = re.search(r'^(?:tags|categories|category)\s*:\s*(\S.+)$', text, re.M | re.I)
    if m:
        val = m.group(1).strip().strip('"\'')
        if val and val not in ('>', '>-', '|', '|-'):
            tags.append(val)

    return tags


def _match_keywords(text_lower: str) -> str:
    """
    Match text against keyword rules.
    Returns the category id with the most keyword hits, or "general".
    """
    scores = {}
    for rule in KEYWORD_RULES:
        count = 0
        for kw in rule["keywords"]:
            if kw in text_lower:
                count += 1
        if count > 0:
            scores[rule["cat"]] = count

    if not scores:
        return "general"

    # Return category with highest score
    return max(scores, key=scores.get)


def categorize_skill(name: str, description: str, skill_md_text: str = "",
                     source_label: str = "") -> str:
    """
    Determine the category for a single skill.

    Priority:
      1. Explicit tags in SKILL.md → map to closest category
      2. Keyword matching on name + description
      3. Source label hints
      4. Fallback: "general"
    """
    # 1. Check explicit tags
    tags = _extract_tags_from_skill_md(skill_md_text)
    if tags:
        # Map tag names to category ids
        tag_text = " ".join(tags).lower()
        for cat_def in CATEGORY_DEFS:
            if cat_def["id"] in tag_text:
                return cat_def["id"]
        # Try keyword matching on tags
        result = _match_keywords(tag_text)
        if result != "general":
            return result

    # 2. Keyword matching on name + description
    combined = f"{name} {description} {source_label}".lower()
    return _match_keywords(combined)


def get_category_defs():
    """Return a copy of category definitions."""
    return [dict(d) for d in CATEGORY_DEFS]


def build_categories_list(skills: list, i18n) -> list:
    """
    Build the categories list for HTML rendering.
    Only includes categories that have at least 1 skill, plus the "all" entry.
    Dynamically picks up categories from the skills, preserving definition order.
    """
    # Count skills per category
    counts = {}
    for s in skills:
        cat = s.get("cat", "general")
        counts[cat] = counts.get(cat, 0) + 1

    total = len(skills)

    # Build ordered list — "all" first, then categories in definition order
    result = [
        {"id": "all", "name": i18n.get("all_categories"), "count": total, "color": "#c27a4e"}
    ]

    cat_lookup = {d["id"]: d for d in CATEGORY_DEFS}

    for cat_def in CATEGORY_DEFS:
        cid = cat_def["id"]
        if cid in counts and counts[cid] > 0:
            result.append({
                "id": cid,
                "name": i18n.get_cat_name(cid),
                "count": counts[cid],
                "color": cat_def["color"],
            })

    # Add any unknown categories not in CATEGORY_DEFS
    known_ids = {d["id"] for d in CATEGORY_DEFS}
    extra_colors = ["#c27a4e", "#6f7eae", "#ae7e4a", "#9e8e4a", "#5e8cad"]
    ci = 0
    for cid, cnt in sorted(counts.items()):
        if cid not in known_ids and cnt > 0:
            result.append({
                "id": cid,
                "name": cid.replace("_", " ").title(),
                "count": cnt,
                "color": extra_colors[ci % len(extra_colors)],
            })
            ci += 1

    return result
