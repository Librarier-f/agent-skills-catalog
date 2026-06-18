# Notion Dark Design System

> Notion 标志性暗色风格 — 温暖、克制、文档驱动的编辑器美学

## 设计理念

- **温暖克制**：不是纯黑，而是带暖灰调的深色背景，视觉舒适
- **文档为王**：所有设计服务于内容阅读和编辑，界面极度克制
- **衬线点缀**：标题使用衬线字体（Georgia），正文无衬线，营造书写感
- **微妙层次**：通过极细微的灰度差异区分层级，几乎不用阴影
- **图标克制**：左侧 emoji 图标系统，彩色但不喧闹

---

## 颜色系统

### 背景色

| Token | 值 | 用途 |
|---|---|---|
| `--bg-primary` | `#191919` | 页面主背景 |
| `--bg-secondary` | `#202020` | 侧边栏、次级面板 |
| `--bg-elevated` | `#2f2f2f` | 弹出菜单、选中态背景 |
| `--bg-hover` | `#ffffff0d` | 悬停态叠加（白色 5% 透明度） |
| `--bg-active` | `#ffffff14` | 按下态叠加（白色 8% 透明度） |

### 文字色

| Token | 值 | 用途 |
|---|---|---|
| `--text-primary` | `#ffffff` | 标题、正文主色 |
| `--text-secondary` | `#9b9a97` | 次要说明、副标题 |
| `--text-tertiary` | `#5a5a5a` | 占位符、禁用态 |
| `--text-inverse` | `#191919` | 彩色按钮上的深色文字 |

### 强调色（Notion 品牌色系）

| Token | 值 | 用途 |
|---|---|---|
| `--accent-blue` | `#2383e2` | 链接、主按钮 |
| `--accent-blue-bg` | `rgba(35,131,226,0.15)` | 蓝色标签背景 |
| `--accent-red` | `#e03e3e` | 删除、错误 |
| `--accent-red-bg` | `rgba(224,62,62,0.15)` | 红色标签背景 |
| `--accent-green` | `#0f7b6c` | 成功、确认 |
| `--accent-green-bg` | `rgba(15,123,108,0.15)` | 绿色标签背景 |
| `--accent-yellow` | `#dfab01` | 警告、提醒 |
| `--accent-yellow-bg` | `rgba(223,171,1,0.15)` | 黄色标签背景 |
| `--accent-purple` | `#6940a5` | 特殊标注 |
| `--accent-purple-bg` | `rgba(105,64,165,0.15)` | 紫色标签背景 |
| `--accent-pink` | `#ad1a72` | 装饰性强调 |
| `--accent-pink-bg` | `rgba(173,26,114,0.15)` | 粉色标签背景 |
| `--accent-orange` | `#d9730d` | 橙色标签 |
| `--accent-orange-bg` | `rgba(217,115,13,0.15)` | 橙色标签背景 |

### 边框色

| Token | 值 | 用途 |
|---|---|---|
| `--border-default` | `#373737` | 通用边框、分割线 |
| `--border-light` | `#ffffff0d` | 极轻分割（白色 5%） |
| `--border-focus` | `#2383e2` | 聚焦态边框 |

---

## 字体规范

### 字体家族

```css
/* 标题 — 衬线，营造书写感 */
font-family: 'Georgia', 'Times New Roman', 'Songti SC', 'Noto Serif SC', serif;

/* 正文 — 系统无衬线 */
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, 'Noto Sans SC', Arial, sans-serif;

/* 等宽 */
font-family: 'SFMono-Regular', 'Menlo', 'Consolas', 'PT Mono', 'Liberation Mono', monospace;
```

### 字号层级

| 层级 | 字号 | 字重 | 行高 | 字间距 | 字体 | 用途 |
|---|---|---|---|---|---|---|
| Title | 40px / 2.5rem | 700 | 1.2 | -0.02em | 衬线 | 页面大标题 |
| H1 | 30px / 1.875rem | 600 | 1.3 | -0.01em | 衬线 | 一级标题 |
| H2 | 24px / 1.5rem | 600 | 1.3 | -0.01em | 衬线 | 二级标题 |
| H3 | 20px / 1.25rem | 600 | 1.4 | 0em | 无衬线 | 三级标题 |
| Body | 16px / 1rem | 400 | 1.5 | -0.011em | 无衬线 | 正文 |
| Body Small | 14px / 0.875rem | 400 | 1.43 | -0.006em | 无衬线 | 辅助文字 |
| Caption | 12px / 0.75rem | 400 | 1.333 | 0em | 无衬线 | 标签、时间 |
| Mono | 14px / 0.875rem | 400 | 1.5 | 0em | 等宽 | 代码 |

---

## 间距系统

基础单位：**4px**

| Token | 值 | 常见用途 |
|---|---|---|
| `--space-0_5` | 2px | 极紧凑间距 |
| `--space-1` | 4px | 图标与文字间距 |
| `--space-2` | 8px | 行内元素间距 |
| `--space-3` | 12px | 按钮内 padding |
| `--space-4` | 16px | 列表项 padding |
| `--space-5` | 20px | 区块间距 |
| `--space-6` | 24px | 卡片内 padding |
| `--space-8` | 32px | 大区块间距 |
| `--space-10` | 40px | 页面水平 padding |
| `--space-12` | 48px | 侧边栏宽度比例 |
| `--space-16` | 64px | 超大分隔 |

---

## 圆角体系

Notion 的圆角偏小，整体感觉更「文档」而非「卡片」。

| Token | 值 | 用途 |
|---|---|---|
| `--radius-sm` | 3px | 小标签、内联元素 |
| `--radius-md` | 4px | 按钮、输入框 |
| `--radius-lg` | 6px | 卡片、对话框 |
| `--radius-xl` | 8px | 大面板 |
| `--radius-full` | 9999px | 药丸按钮 |

---

## 阴影系统

Notion 极少使用阴影，层次靠背景色差异表达。

| 层级 | 值 | 用途 |
|---|---|---|
| 无阴影 | `none` | 默认状态 |
| 轻阴影 | `0 0 0 1px rgba(255,255,255,0.05)` | 仅用于区分叠加层 |
| 浮动 | `0 4px 24px rgba(0,0,0,0.4)` | 模态框、弹出菜单 |

---

## 组件样式

### 按钮

#### Primary Button

```css
background: #2383e2;
color: #ffffff;
border: none;
border-radius: 4px;
padding: 6px 12px;
font-size: 14px;
font-weight: 500;
transition: background 20ms ease-in;
```

**悬停态**：`background: #1b6ec2;`

#### Default Button

```css
background: transparent;
color: #ffffff;
border: 1px solid #373737;
border-radius: 4px;
padding: 6px 12px;
font-size: 14px;
font-weight: 500;
```

**悬停态**：`background: rgba(255,255,255,0.05);`

#### Danger Button

```css
background: #e03e3e;
color: #ffffff;
border: none;
border-radius: 4px;
padding: 6px 12px;
font-size: 14px;
font-weight: 500;
```

### 输入框

```css
background: transparent;
border: 1px solid #373737;
border-radius: 4px;
padding: 8px 10px;
font-size: 16px;
color: #ffffff;
transition: border-color 150ms;
```

**聚焦态**：`border-color: #2383e2; box-shadow: 0 0 0 2px rgba(35,131,226,0.2);`

### 卡片

```css
background: #202020;
border: 1px solid #373737;
border-radius: 6px;
padding: 16px;
/* 无阴影，纯靠边框和背景色区分 */
```

### 标签（Callout / Tag）

```css
background: rgba(35,131,226,0.15);
color: #529cca;
border-radius: 3px;
padding: 2px 6px;
font-size: 12px;
font-weight: 500;
```

### 侧边栏项目

```css
padding: 4px 8px;
border-radius: 4px;
font-size: 14px;
color: #9b9a97;
transition: background 20ms ease-in;
```

**悬停态**：`background: rgba(255,255,255,0.05); color: #ffffff;`

**选中态**：`background: rgba(255,255,255,0.08); color: #ffffff;`

---

## 图标规范

- 使用 Notion 原生 emoji 系统（彩色 emoji 作为页面/分类图标）
- 或使用极简线条图标，stroke-width: 1.5–2
- 默认尺寸：20px
- 默认颜色：`#9b9a97`（secondary text）
- 悬停颜色：`#ffffff`

---

## 动效规范

Notion 的动效极其克制，几乎只用最基础的过渡。

| 属性 | 值 |
|---|---|
| 标准过渡 | `20ms ease-in` |
| 面板展开 | `200ms ease` |
| 淡入 | `opacity 200ms ease` |

---

## 布局原则

- **侧边栏宽度**：240px（可折叠）
- **内容区最大宽度**：900px（文档编辑器）
- **页面水平 padding**：96px（桌面端宽屏）/ 24px（窄屏）
- **响应式断点**：
  - Mobile: < 640px（侧边栏收起为 overlay）
  - Desktop: ≥ 640px

---

## 特征性视觉元素

1. **Emoji 图标**：每个页面/分类都有一个彩色 emoji 前缀，是 Notion 最具辨识度的视觉元素
2. **衬线标题**：Georgia 字体的标题，营造「正在书写」的感觉
3. **极细边框**：`1px solid #373737`，几乎不可见但有效分割空间
4. **温暖灰色调**：不是冷灰，而是带微暖的 `#191919`、`#202020`
5. **斜杠命令**：`/` 触发的命令面板是 Notion 的交互标志
6. **面包屑导航**：页面顶部的层级路径，用 `›` 分隔

---

## 可访问性

- 文字与背景对比度 ≥ 4.5:1（WCAG AA）
- 聚焦环：`box-shadow: 0 0 0 2px rgba(35,131,226,0.2);`
- 所有交互元素最小触摸区域：44px × 44px
- 使用 `#ffffff` 主文字确保暗色下的可读性
