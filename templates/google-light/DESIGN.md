# Google Light Design System

> Google 标志性亮色风格 — 干净、友好、充满活力的 Material 美学

## 设计理念

- **干净明亮**：纯白背景为主，内容为王
- **色彩活力**：Google 四色（蓝、红、黄、绿）作为点缀，大面积留白
- **友好圆润**：大圆角、柔和阴影、亲切的交互反馈
- **层次分明**：通过微妙的 elevation（阴影层级）区分内容优先级
- **Typography 优先**：Roboto 字族，清晰的字重层级

---

## 颜色系统

### 背景色

| Token | 值 | 用途 |
|---|---|---|
| `--bg-primary` | `#ffffff` | 页面主背景 |
| `--bg-secondary` | `#f8f9fa` | 次级表面、侧边栏 |
| `--bg-tertiary` | `#f1f3f4` | 卡片悬停、输入框背景 |
| `--bg-elevated` | `#ffffff` | 弹出层、下拉菜单（配合阴影） |

### 文字色

| Token | 值 | 用途 |
|---|---|---|
| `--text-primary` | `#202124` | 标题、正文主色 |
| `--text-secondary` | `#5f6368` | 次要说明文字 |
| `--text-tertiary` | `#9aa0a6` | 占位符、禁用态文字 |
| `--text-on-color` | `#ffffff` | 彩色按钮上的文字 |

### Google 四色（品牌色）

| Token | 值 | 用途 |
|---|---|---|
| `--google-blue` | `#4285f4` | 主按钮、链接、强调 |
| `--google-red` | `#ea4335` | 错误状态、次要强调 |
| `--google-yellow` | `#fbbc05` | 警告、星标、评分 |
| `--google-green` | `#34a853` | 成功状态、确认 |

### 四色浅色变体（用于背景/标签）

| Token | 值 | 用途 |
|---|---|---|
| `--blue-light` | `#e8f0fe` | 蓝色标签背景 |
| `--red-light` | `#fce8e6` | 红色标签背景 |
| `--yellow-light` | `#fef7e0` | 黄色标签背景 |
| `--green-light` | `#e6f4ea` | 绿色标签背景 |

### 边框色

| Token | 值 | 用途 |
|---|---|---|
| `--border-default` | `#dadce0` | 通用边框、分割线 |
| `--border-light` | `#e8eaed` | 轻量分割 |
| `--border-focus` | `#4285f4` | 聚焦态边框 |

---

## 字体规范

### 字体家族

```css
font-family: 'Google Sans', 'Roboto', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, sans-serif;
```

> `Google Sans` 用于标题，`Roboto` 用于正文，`Noto Sans SC` 用于中文回退。

### 字号层级

| 层级 | 字号 | 字重 | 行高 | 字间距 | 用途 |
|---|---|---|---|---|---|
| Display | 40px / 2.5rem | 400 | 1.2 | -0.5px | 大标题、落地页 |
| H1 | 32px / 2rem | 400 | 1.25 | -0.25px | 页面标题 |
| H2 | 24px / 1.5rem | 400 | 1.333 | 0px | 区块标题 |
| H3 | 20px / 1.25rem | 500 | 1.4 | 0.15px | 卡片标题 |
| Body1 | 16px / 1rem | 400 | 1.5 | 0.15px | 正文 |
| Body2 | 14px / 0.875rem | 400 | 1.43 | 0.25px | 说明文字 |
| Caption | 12px / 0.75rem | 400 | 1.333 | 0.4px | 标签、时间戳 |
| Button | 14px / 0.875rem | 500 | 1.43 | 0.25px | 按钮文字（大写时 letter-spacing: 0.75px） |

---

## 间距系统

基础单位：**4px**

| Token | 值 | 常见用途 |
|---|---|---|
| `--space-1` | 4px | 图标与文字间距 |
| `--space-2` | 8px | 紧凑元素间距 |
| `--space-3` | 12px | 按钮内 padding |
| `--space-4` | 16px | 卡片内 padding |
| `--space-5` | 20px | 区块间距 |
| `--space-6` | 24px | 页面边距（移动端） |
| `--space-8` | 32px | 区块大间距 |
| `--space-10` | 40px | 页面边距（桌面端） |
| `--space-12` | 48px | Hero 区域 padding |
| `--space-16` | 64px | 超大区块分隔 |

---

## 圆角体系

| Token | 值 | 用途 |
|---|---|---|
| `--radius-sm` | 4px | 小标签、Chip |
| `--radius-md` | 8px | 按钮、输入框 |
| `--radius-lg` | 12px | 卡片、对话框 |
| `--radius-xl` | 16px | 大卡片、底部弹窗 |
| `--radius-full` | 9999px | 药丸按钮、头像 |

---

## 阴影系统（Elevation）

Google Material 的核心：通过阴影层级表达界面深度。

| 层级 | 值 | 用途 |
|---|---|---|
| Elevation 0 | `none` | 平面内容、背景层 |
| Elevation 1 | `0 1px 2px 0 rgba(60,64,67,0.3), 0 1px 3px 1px rgba(60,64,67,0.15)` | 悬停态卡片 |
| Elevation 2 | `0 1px 2px 0 rgba(60,64,67,0.3), 0 2px 6px 2px rgba(60,64,67,0.15)` | 浮动按钮、搜索栏 |
| Elevation 3 | `0 4px 8px 3px rgba(60,64,67,0.15), 0 1px 3px rgba(60,64,67,0.3)` | 菜单、下拉 |
| Elevation 4 | `0 6px 10px 4px rgba(60,64,67,0.15), 0 2px 3px rgba(60,64,67,0.3)` | 对话框 |
| Elevation 5 | `0 8px 12px 6px rgba(60,64,67,0.15), 0 4px 4px rgba(60,64,67,0.3)` | 最高层弹窗 |

---

## 组件样式

### 按钮

#### Filled Button（主按钮）

```css
background: #4285f4;
color: #ffffff;
border: none;
border-radius: 8px;
padding: 10px 24px;
font-size: 14px;
font-weight: 500;
letter-spacing: 0.25px;
box-shadow: none;
transition: box-shadow 200ms cubic-bezier(0.4, 0, 0.2, 1), background 200ms;
```

**悬停态**：`box-shadow: 0 1px 2px 0 rgba(60,64,67,0.3), 0 1px 3px 1px rgba(60,64,67,0.15);`

#### Outlined Button（描边按钮）

```css
background: transparent;
color: #4285f4;
border: 1px solid #dadce0;
border-radius: 8px;
padding: 10px 24px;
font-size: 14px;
font-weight: 500;
```

#### Text Button（文字按钮）

```css
background: transparent;
color: #4285f4;
border: none;
border-radius: 8px;
padding: 10px 12px;
font-size: 14px;
font-weight: 500;
```

#### Icon Button（图标按钮）

```css
background: transparent;
border: none;
border-radius: 50%;
padding: 8px;
color: #5f6368;
```

### 输入框

```css
background: #ffffff;
border: 1px solid #dadce0;
border-radius: 8px;
padding: 16px;
font-size: 16px;
color: #202124;
transition: border-color 200ms;
```

**聚焦态**：`border-color: #4285f4; border-width: 2px; padding: 15px;`

### 卡片

```css
background: #ffffff;
border: 1px solid #dadce0;
border-radius: 12px;
padding: 16px;
/* 无默认阴影，悬停时提升 */
transition: box-shadow 200ms cubic-bezier(0.4, 0, 0.2, 1);
```

**悬停态**：`box-shadow: 0 1px 2px 0 rgba(60,64,67,0.3), 0 1px 3px 1px rgba(60,64,67,0.15);`

### Chip / Tag

```css
background: #e8f0fe;
color: #1967d2;
border: none;
border-radius: 16px;
padding: 4px 12px;
font-size: 12px;
font-weight: 500;
```

### 搜索栏

```css
background: #f1f3f4;
border: 1px solid transparent;
border-radius: 24px;
padding: 12px 16px;
font-size: 16px;
transition: background 200ms, box-shadow 200ms;
```

**聚焦态**：`background: #ffffff; border-color: transparent; box-shadow: 0 1px 2px 0 rgba(60,64,67,0.3), 0 2px 6px 2px rgba(60,64,67,0.15);`

---

## 图标规范

- 使用 [Material Symbols Rounded](https://fonts.google.com/icons)（圆润风格）
- 默认尺寸：24px
- 默认颜色：`#5f6368`（secondary text）
- 触摸目标：至少 48px × 48px

---

## 动效规范

| 属性 | 值 |
|---|---|
| 标准过渡 | `200ms cubic-bezier(0.4, 0, 0.2, 1)` |
| 进入动画 | `300ms cubic-bezier(0, 0, 0.2, 1)` |
| 退出动画 | `200ms cubic-bezier(0.4, 0, 1, 1)` |
| 弹性动画 | `500ms cubic-bezier(0.34, 1.56, 0.64, 1)` |

---

## 布局原则

- **最大内容宽度**：1200px（居中）
- **页面水平 padding**：桌面 40px，移动端 16px
- **栅格**：12 列，间距 24px
- **响应式断点**：
  - Mobile: < 600px
  - Tablet: 600–1023px
  - Desktop: ≥ 1024px

---

## 特征性视觉元素

1. **四色条纹**：Google Logo 的蓝红黄绿四色可作为装饰线或加载指示器
2. **浮动操作按钮（FAB）**：圆形，56px，Elevation 2，品牌蓝色
3. **搜索居中**：Google 首页式的大面积留白 + 居中搜索框
4. **Material You 圆角**：大面积使用 12px–16px 圆角，界面感更亲切
5. **微妙渐变**：避免大面积渐变，仅在 hover/active 状态使用极微弱的色阶变化

---

## 可访问性

- 文字与背景对比度 ≥ 4.5:1（WCAG AA）
- 聚焦环：`outline: 2px solid #4285f4; outline-offset: 2px;`
- 所有交互元素最小触摸区域：48px × 48px
- 不依赖颜色单独传达信息（配合图标/文字）
