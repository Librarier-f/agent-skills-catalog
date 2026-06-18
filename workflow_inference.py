#!/usr/bin/env python3
"""
Smart workflow inference engine.

Instead of hardcoded workflows.json, this module infers useful workflows
from the set of skills actually installed by the user.

Each rule defines:
  - title_en / title_zh:   Workflow display names
  - icon:                  Emoji icon
  - color:                 Accent color
  - requires_any:          At least one of these skill names must be present
  - includes_keywords:     Additional skill names to include if present
  - min_match:             Minimum total skills that must match to show workflow
"""


WORKFLOW_RULES = [
    {
        "title_en": "Feature Development",
        "title_zh": "新功能开发",
        "icon": "⚡",
        "color": "#c27a4e",
        "requires_any": ["brainstorming", "writing-plans", "prototype", "planning"],
        "includes_keywords": [
            "brainstorming", "writing-plans", "prototype", "planning",
            "tdd", "test-driven-development", "systematic-debugging",
            "requesting-code-review", "code-reviewer",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Frontend Page Development",
        "title_zh": "前端页面开发",
        "icon": "🎨",
        "color": "#ae6f8b",
        "requires_any": ["frontend-design", "ui-ux-pro-max", "huashu-design"],
        "includes_keywords": [
            "frontend-design", "ui-ux-pro-max", "huashu-design",
            "figma-use", "figma-implement-design", "brand-design",
            "brand-guidelines", "theme-factory",
            "edgeone-pages-deploy", "deploy",
        ],
        "min_match": 1,
    },
    {
        "title_en": "Bug Investigation",
        "title_zh": "Bug 排查修复",
        "icon": "🐛",
        "color": "#5a9e6e",
        "requires_any": ["diagnose", "systematic-debugging", "debugger"],
        "includes_keywords": [
            "diagnose", "systematic-debugging", "debugger",
            "tdd", "test-driven-development",
        ],
        "min_match": 1,
    },
    {
        "title_en": "PRD & Requirement Splitting",
        "title_zh": "PRD 与需求拆分",
        "icon": "📋",
        "color": "#8b6fae",
        "requires_any": ["brainstorming", "create-prd", "to-prd", "writing-plans"],
        "includes_keywords": [
            "brainstorming", "create-prd", "to-prd",
            "to-issues", "writing-plans",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Market Research",
        "title_zh": "市场调研与竞品分析",
        "icon": "🔍",
        "color": "#4a8e9e",
        "requires_any": [
            "deep-research", "firecrawl-search", "fact-checker",
            "competitive-analysis", "market-sizing",
        ],
        "includes_keywords": [
            "deep-research", "firecrawl-search", "firecrawl-scrape",
            "fact-checker", "competitive-analysis", "market-sizing",
            "find-docs", "context7-mcp",
        ],
        "min_match": 1,
    },
    {
        "title_en": "Design ↔ Code",
        "title_zh": "设计与代码互转",
        "icon": "🖌️",
        "color": "#6f7eae",
        "requires_any": ["figma-use", "figma-implement-design", "figma-generate-design"],
        "includes_keywords": [
            "figma-use", "figma-implement-design", "figma-generate-design",
            "figma-generate-library", "figma-code-connect-components",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Document Processing",
        "title_zh": "文档办公处理",
        "icon": "📄",
        "color": "#b8944a",
        "requires_any": ["docx", "pdf", "xlsx", "pptx"],
        "includes_keywords": [
            "docx", "pdf", "xlsx", "pptx", "xmind",
            "doc-coauthoring",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Architecture Review",
        "title_zh": "架构评估改进",
        "icon": "🏗️",
        "color": "#8e9e4a",
        "requires_any": ["zoom-out", "improve-codebase-architecture"],
        "includes_keywords": [
            "zoom-out", "improve-codebase-architecture",
            "code-reviewer", "requesting-code-review",
        ],
        "min_match": 1,
    },
    {
        "title_en": "Automated Scheduling",
        "title_zh": "定时任务与自动化",
        "icon": "⏰",
        "color": "#c27a4e",
        "requires_any": ["loop", "babysit", "dispatching-parallel-agents"],
        "includes_keywords": [
            "loop", "babysit", "dispatching-parallel-agents",
            "subagent-driven-development",
        ],
        "min_match": 1,
    },
    {
        "title_en": "Go-to-Market Strategy",
        "title_zh": "产品上市 GTM",
        "icon": "🚀",
        "color": "#5e8cad",
        "requires_any": ["gtm-strategy", "competitive-battlecard", "growth-loops"],
        "includes_keywords": [
            "gtm-strategy", "competitive-battlecard", "growth-loops",
            "gtm-motions", "market-sizing", "ideal-customer-profile",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Data-driven Decisions",
        "title_zh": "数据驱动决策",
        "icon": "📊",
        "color": "#7a8e9e",
        "requires_any": ["sql-queries", "ab-test-analysis", "cohort-analysis", "data-analyst"],
        "includes_keywords": [
            "sql-queries", "ab-test-analysis", "cohort-analysis",
            "metrics-dashboard", "data-analyst",
        ],
        "min_match": 2,
    },
    {
        "title_en": "Content Creation",
        "title_zh": "内容创作流程",
        "icon": "✍️",
        "color": "#8e9e4a",
        "requires_any": ["content-creator", "technical-writer", "editor"],
        "includes_keywords": [
            "content-creator", "technical-writer", "editor",
            "email-drafter", "meeting-notes", "doc-coauthoring",
        ],
        "min_match": 2,
    },
]


def infer_workflows(installed_skill_names: set, lang: str = "en") -> list:
    """
    Given a set of installed skill names, return a list of workflow objects
    that can be rendered in the HTML.

    Each returned workflow has: title, icon, color, steps (list of skill names).
    """
    workflows = []

    for rule in WORKFLOW_RULES:
        # Check requires_any — at least one must be installed
        has_required = any(s in installed_skill_names for s in rule["requires_any"])
        if not has_required:
            continue

        # Collect matching steps from includes_keywords
        steps = [s for s in rule["includes_keywords"] if s in installed_skill_names]

        # Check minimum match count
        if len(steps) < rule["min_match"]:
            continue

        # Pick title based on language
        title = rule["title_zh"] if lang == "zh" else rule["title_en"]

        workflows.append({
            "title": title,
            "icon": rule["icon"],
            "color": rule["color"],
            "steps": steps,
        })

    return workflows
