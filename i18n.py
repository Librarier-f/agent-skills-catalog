#!/usr/bin/env python3
"""
i18n — Internationalization strings for the skills-catalog HTML output.

Supports: English (en), Chinese (zh).
Usage:
    from i18n import I18n
    t = I18n("zh")
    t.get("page_title")  # => "Agent Skills 速查表"
"""


STRINGS = {
    "en": {
        # ── Page chrome ──────────────────────────────────────
        "page_title":           "Agent Skills Catalog",
        "header_title":         "Agent Skills Catalog",
        "header_stat_prefix":   "Total",
        "header_stat_suffix":   "Skills",
        "updated_label":        "Updated",

        # ── Search ───────────────────────────────────────────
        "search_placeholder":   "Search skill name, description…",
        "search_focus_hint":    "focus",

        # ── Sidebar ──────────────────────────────────────────
        "sidebar_title":        "Categories",
        "all_categories":       "All",

        # ── Content header ───────────────────────────────────
        "shown_count_prefix":   "Showing",
        "shown_count_suffix":   "items",
        "back_btn":             "← Back to all",
        "sort_label":           "Sort",
        "sort_default":         "Default",
        "sort_name_asc":        "Name A→Z",
        "sort_name_desc":       "Name Z→A",
        "sort_by_cat":          "By category",

        # ── Workflows ───────────────────────────────────────
        "workflows_title":      "Common Workflows",
        "workflows_hint":       "Click to filter matching Skills",

        # ── Card ─────────────────────────────────────────────
        "when_label":           "WHEN TO USE",
        "when_fallback":        "Use when a task falls under the `{name}` domain.",

        # ── Empty state ──────────────────────────────────────
        "no_results_title":     "No matching Skills found",
        "no_results_hint":      'Try different keywords, or switch to "All"',

        # ── Footer ───────────────────────────────────────────
        "footer":               "Agent Skills Catalog · Generated from your local environment",

        # ── Category names (generic) ─────────────────────────
        "cat_development":      "Development & Testing",
        "cat_design":           "Design & Frontend",
        "cat_documentation":    "Documentation & Office",
        "cat_research":         "Research & Crawling",
        "cat_deployment":       "Deployment & API",
        "cat_workflow":         "Workflow & Automation",
        "cat_meta":             "Meta & Agent Skills",
        "cat_content":          "Writing & Content",
        "cat_education":        "Education & Learning",
        "cat_data":             "Data & Analytics",
        "cat_general":          "General",

        # ── Interactive prompts (CLI) ────────────────────────
        "prompt_select_platform":   "Select your Agent platform(s):",
        "prompt_enter_numbers":     "Enter numbers (comma-separated)",
        "prompt_custom_path":       "Enter custom skill directory path:",
        "prompt_language":          "Output language? (en/zh)",
        "prompt_translate":         "Translate skill descriptions to target language? (y/n)",
        "prompt_scan_start":        "Scanning skills...",
        "prompt_done":              "Done! Output:",
        "prompt_select_theme_title":"Select UI Theme:",
        "theme_default":             "Default (Tech Dark)",
        "theme_google":              "Google (Light)",
        "theme_notion":              "Notion/Motion (Dark)",
        "prompt_enter_theme":        "Enter number (1-3)",
    },

    "zh": {
        # ── 页面框架 ─────────────────────────────────────────
        "page_title":           "Agent Skills 速查表",
        "header_title":         "Agent Skills 速查表",
        "header_stat_prefix":   "共",
        "header_stat_suffix":   "个 Skill",
        "updated_label":        "更新于",

        # ── 搜索 ─────────────────────────────────────────────
        "search_placeholder":   "搜索 skill 名称、作用…",
        "search_focus_hint":    "聚焦",

        # ── 侧边栏 ───────────────────────────────────────────
        "sidebar_title":        "分类目录",
        "all_categories":       "全部",

        # ── 内容区头部 ────────────────────────────────────────
        "shown_count_prefix":   "共",
        "shown_count_suffix":   "个",
        "back_btn":             "← 返回全部",
        "sort_label":           "排序",
        "sort_default":         "默认排序",
        "sort_name_asc":        "名称 A→Z",
        "sort_name_desc":       "名称 Z→A",
        "sort_by_cat":          "按分类",

        # ── 工作流 ───────────────────────────────────────────
        "workflows_title":      "常用工作流",
        "workflows_hint":       "点击筛选对应 Skill 组合",

        # ── 卡片 ─────────────────────────────────────────────
        "when_label":           "何时调用",
        "when_fallback":        "任务属于 `{name}` 领域时使用。",

        # ── 空状态 ───────────────────────────────────────────
        "no_results_title":     "没有找到匹配的 Skill",
        "no_results_hint":      "试试其他关键词，或切换到「全部」分类",

        # ── 页脚 ─────────────────────────────────────────────
        "footer":               "Agent Skills Catalog · 按当前环境整理",

        # ── 分类名称 ─────────────────────────────────────────
        "cat_development":      "开发与调试",
        "cat_design":           "设计与前端",
        "cat_documentation":    "文档与办公",
        "cat_research":         "抓取与调研",
        "cat_deployment":       "部署与 API",
        "cat_workflow":         "工程工作流",
        "cat_meta":             "Agent 元技能",
        "cat_content":          "写作与研究",
        "cat_education":        "教育与学习",
        "cat_data":             "数据与分析",
        "cat_general":          "通用",

        # ── CLI 交互提示 ─────────────────────────────────────
        "prompt_select_platform":   "请选择你的 Agent 平台：",
        "prompt_enter_numbers":     "输入编号（逗号分隔）",
        "prompt_custom_path":       "请输入自定义 skill 目录路径：",
        "prompt_language":          "输出语言？(en/zh)",
        "prompt_translate":         "是否将 skill 描述翻译为目标语言？(y/n)",
        "prompt_scan_start":        "正在扫描 Skills...",
        "prompt_done":              "完成！输出文件：",
        "prompt_select_theme_title":"请选择 UI 主题：",
        "theme_default":             "默认科技暗黑 (Default Tech Dark)",
        "theme_google":              "谷歌活力亮色 (Google Light)",
        "theme_notion":              "Notion/Motion 极简暗黑 (Notion Dark)",
        "prompt_enter_theme":        "输入编号 (1-3)",
    },
}


class I18n:
    """Simple i18n helper — wraps the STRINGS dict for a chosen language."""

    def __init__(self, lang: str = "en"):
        self.lang = lang if lang in STRINGS else "en"
        self._strings = STRINGS[self.lang]

    def get(self, key: str, **kwargs) -> str:
        """
        Get a translated string by key.
        Supports {placeholder} formatting via kwargs.
        """
        val = self._strings.get(key, key)
        if kwargs:
            try:
                return val.format(**kwargs)
            except (KeyError, IndexError):
                return val
        return val

    def get_cat_name(self, cat_id: str) -> str:
        """Get translated category name by its internal id."""
        key = f"cat_{cat_id}"
        return self._strings.get(key, cat_id.replace("_", " ").title())
