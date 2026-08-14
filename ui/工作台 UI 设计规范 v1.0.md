# 工作台 UI 设计规范 v1.0

> 版本：v1.0
> 风格方向：Google 极简线条风（参考 Google Bug Hunters）
> 适用范围：工作台所有新页面开发
> 约束：单文件 HTML、内联 CSS、无外部框架、CSS 变量驱动

---

## 1. 设计哲学

### 1.1 风格定位

Google 极简线条风——一种以**纯文字和细线**为唯一视觉手段的界面风格。不依赖色块、阴影、圆角或图片来建立层级，所有信息关系通过**字号对比、字重差异、留白幅度**来传达。

### 1.2 核心原则

| 原则 | 说明 |
|------|------|
| **纯文字驱动** | 界面 90% 以上是文字。图标仅在必要时出现，且为线条风格。 |
| **无背景色层次** | 禁止用背景色差异区分区块。整个页面在同一个底色上，区块靠留白分隔。 |
| **Hover 只用文字/边框变化** | Hover 时允许文字变亮、边框变亮、出现下划线。绝对禁止背景色变化。 |
| **极简线条图标** | 所有图标为 stroke-only，1.5–2px 线宽，无填充，无渐变，无彩色。 |
| **极端留白** | 区块之间留白 ≥ 48px，组件内部留白 ≥ 24px。宁可空，不要挤。 |

### 1.3 反模式（明确禁止）

| 禁止项 | 说明 |
|--------|------|
| 大圆角 | 圆角半径最大 4px（按钮/输入框），卡片和容器为 0px。 |
| 背景色 Hover | Hover 时禁止改变任何元素的背景色。 |
| 卡片阴影 | 完全禁止 box-shadow，包括 "微妙的" 投影。 |
| 彩色装饰条 | 禁止左侧/顶部彩色条（如激活态蓝条、左侧绿条）。 |
| 渐变色 | 禁止任何线性或径向渐变。 |
| 背景图/纹理 | 禁止使用任何背景图片、底纹、网格线。 |
| 高信息密度 | 禁止在一个屏幕内堆砌超过 3 个主要区块。 |

---

## 2. 色彩系统

### 2.1 深色模式色板

```css
:root {
  --bg: #0d0d0d;              /* 页面主背景 */
  --surface: #111111;          /* 卡片/浮层背景（极少使用，尽量与 --bg 一致） */
  --text: #e8e8e8;             /* 主文字 */
  --text-secondary: #777777;   /* 次要文字、标签、说明 */
  --text-muted: #444444;       /* 占位符、禁用态、分割线文字 */
  --hairline: #2a2a2a;         /* 细线边框、分割线 */
  --hairline-hover: #444444;    /* hover 时的边框变亮目标值 */
  --accent: #e8e8e8;           /* 主强调色（在深色下为亮白） */
  --accent-hover: #ffffff;     /* 强调 hover */
}
```

### 2.2 浅色模式色板

```css
[data-theme="light"] {
  --bg: #ffffff;
  --surface: #fafafa;
  --text: #111111;
  --text-secondary: #666666;
  --text-muted: #aaaaaa;
  --hairline: #e0e0e0;
  --hairline-hover: #999999;
  --accent: #111111;
  --accent-hover: #000000;
}
```

### 2.3 色彩使用规则

| 变量 | 使用场景 |
|------|----------|
| `--bg` | 页面 body 背景、所有区块底层。 |
| `--text` | 主标题、正文、侧边栏激活态文字、按钮填充态文字。 |
| `--text-secondary` | 副标题、说明文字、标签、折叠头、时间戳。 |
| `--text-muted` | 占位符、禁用项、分割线文字、空状态提示。 |
| `--hairline` | 卡片边框、分割线、输入框底线、侧边栏分隔。 |
| `--hairline-hover` | 卡片/列表项 hover 时边框目标色、hover 态细线。 |
| `--accent` | 主按钮填充背景、激活态文字（深色下等同于 --text）。 |
| `--accent-hover` | 主按钮 hover 背景、激活态 hover 文字。 |

### 2.4 禁止使用清单

- 禁止引入任何彩色（红/蓝/绿/橙等）作为功能色。
- 禁止用 `rgba()` 透明度来模拟层级（保持全部不透明色值）。
- 禁止在深色模式下使用纯黑 `#000000` 作为背景（使用 `#0d0d0d`）。
- 禁止在浅色模式下使用纯白 `#ffffff` 作为文字（使用 `#111111`）。

---

## 3. 字体与排版

### 3.1 字体栈

```css
font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
```

- 西文优先 Inter，中文回退至系统字体栈。
- 全局禁用字体平滑灰度抗锯齿（在深色模式下保持默认）。

### 3.2 字号层级表

| 层级 | 字号 | 字重 | 行高 | 字间距 | 颜色 | 用途 |
|------|------|------|------|--------|------|------|
| 超大标题 | 48px | 700 | 1.1 | -0.02em | --text | 首页 Hero 唯一大标题 |
| 页面标题 | 32px | 600 | 1.2 | -0.01em | --text | 页面顶部标题 |
| 区块标题 | 24px | 600 | 1.3 | -0.01em | --text | Section 标题 |
| 卡片标题 | 18px | 600 | 1.4 | 0 | --text | 卡片/入口标题 |
| 正文 | 15px | 400 | 1.6 | 0 | --text | 段落内容 |
| 次要文字 | 13px | 400 | 1.5 | 0 | --text-secondary | 说明、时间、来源 |
| 标签/标签页 | 11px | 500 | 1.4 | 0.05em | --text-secondary | 小标签、uppercase 标签（英文） |
| 折叠头 | 13px | 500 | 1.4 | 0.01em | --text-secondary | 折叠面板头部 |

### 3.3 中文排版特殊规则

| 规则 | 说明 |
|------|------|
| 标题负字间距 | 所有 ≥18px 的标题使用负 `letter-spacing`（-0.01em 至 -0.02em），让中文更紧凑有力。 |
| 标签 uppercase + 宽字间距 | 英文标签使用 `text-transform: uppercase; letter-spacing: 0.05em;`，中文标签不使用 uppercase。 |
| 行高 ≥1.5 | 中文正文行高不得低于 1.5，确保阅读舒适度。 |
| 禁用 font-weight 100/200 | 中文在屏幕显示下过细会发虚，最细使用 400。 |

### 3.4 字体反模式

| 禁止项 | 说明 |
|--------|------|
| 彩色文字 | 禁止用彩色文字表示状态（如红色错误、绿色成功）。用文字内容或图标传达。 |
| 下划线链接 | 默认状态禁止下划线。Hover 时才出现 `text-decoration: underline`。 |
| 多字体混排 | 禁止在同一页面引入超过一种西文字体。 |
| 小于 11px | 任何场景字号不得低于 11px。 |

---

## 4. 间距系统

### 4.1 基础间距单位

以 **4px** 为最小原子单位，所有间距值为 4 的倍数。

常用令牌：

| 令牌 | 值 | 使用场景 |
|------|-----|----------|
| `space-xs` | 4px | 图标与文字之间、紧凑内联间距 |
| `space-sm` | 8px | 按钮内横向间距、小间隙 |
| `space-md` | 16px | 列表项内部、卡片内边距起步 |
| `space-lg` | 24px | 卡片内边距、表单字段间距 |
| `space-xl` | 32px | 组件之间 |
| `space-2xl` | 48px | Section 之间 |
| `space-3xl` | 64px | 页面顶部/底部留白 |
| `space-4xl` | 96px | Hero 区块上下留白 |

### 4.2 区块间距

| 场景 | 间距规则 |
|------|----------|
| Section 之间 | `margin-top: 48px`（`space-2xl`）|
| Section 内部首个元素 | `padding-top: 0` |
| Section 标题与内容 | `margin-top: 24px`（`space-lg`）|
| 页面顶部到首个 Section | `padding-top: 64px`（`space-3xl`）|
| 页面底部 | `padding-bottom: 96px`（`space-4xl`）|

### 4.3 组件间距

| 场景 | 间距规则 |
|------|----------|
| 卡片内边距 | `padding: 24px` |
| 列表项间距 | `margin-bottom: 0`，用 `padding: 16px 0` + 底边框分隔 |
| 按钮内部 | `padding: 8px 16px`（填充按钮）/ `padding: 6px 12px`（边框按钮）|
| 按钮之间 | `margin-left: 8px` |
| 表单字段间距 | `margin-bottom: 24px` |
| 输入框内边距 | `padding: 8px 0`（无边框型，只留上下）|

### 4.4 留白原则

- **宁可断，不要连**：两个区块之间留白不足时，宁可把一个区块移到下一屏，也不要压缩间距。
- **单屏 ≤ 3 个主区块**：一个视口高度内，不要出现超过 3 个带标题的独立区块。
- **卡片内留白 ≥ 文字高度的 1.5 倍**：确保文字不贴边。

---

## 5. 布局规范

### 5.1 页面结构

```
+------------------------------------------+
|  Sidebar (240px)  |  Main (flex: 1)      |
|  fixed            |  scrollable          |
|                   |                      |
|  - 导航链接       |  - Section 1          |
|  - 用户信息       |  - Section 2          |
|                   |  - Section 3          |
+------------------------------------------+
```

```css
body {
  display: flex;
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
}

.sidebar {
  width: 240px;
  flex-shrink: 0;
  position: fixed;
  height: 100vh;
  border-right: 1px solid var(--hairline);
  padding: 32px 24px;
}

.main {
  margin-left: 240px;
  flex: 1;
  padding: 64px 48px 96px;
  min-height: 100vh;
}
```

### 5.2 网格系统

卡片网格使用 CSS Grid：

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 24px;
}
```

- `minmax(240px, 1fr)`：卡片最小宽度 240px，自动填充列数。
- `gap: 24px`：卡片间距固定 24px。

### 5.3 响应式断点

| 断点 | 行为 |
|------|------|
| `< 768px` | 侧边栏隐藏，主区 `margin-left: 0`，通过汉堡菜单触发抽屉导航。 |
| `768px–1024px` | 侧边栏收缩至 200px，主区 `padding: 48px 32px`。 |
| `> 1024px` | 完整布局，侧边栏 240px，主区最大宽度 1200px 并居中。 |

### 5.4 抽屉规范

- 抽屉宽度：**420px**，从右侧滑入。
- 触发方式：挤开式（push），主区内容向右偏移 420px，**非覆盖式**。
- 分隔：抽屉与主区之间用 `1px solid var(--hairline)` 边框分隔。
- 抽屉头部：标题 18px + 关闭按钮（线条风格 X）。
- 抽屉内容：`padding: 24px`。

```css
.drawer {
  width: 420px;
  border-left: 1px solid var(--hairline);
  background: var(--bg);
  padding: 24px;
  flex-shrink: 0;
}
```

---

## 6. 组件规范

### 6.1 侧边栏导航

**DOM 结构：**

```html
<nav class="sidebar-nav">
  <a href="#" class="nav-item active">仪表盘</a>
  <a href="#" class="nav-item">文件</a>
  <a href="#" class="nav-item">收藏</a>
  <a href="#" class="nav-item">设置</a>
</nav>
```

**CSS：**

```css
.nav-item {
  display: block;
  padding: 10px 16px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  border-left: 2px solid transparent;
  transition: color 0.15s ease, border-color 0.15s ease;
}

.nav-item:hover {
  color: var(--text);
  /* 禁止 background-color 变化 */
}

.nav-item.active {
  color: var(--text);
  border-left-color: var(--text);
  /* 激活态用白字+左侧细线，禁止彩色条 */
}
```

**禁止：**
- 禁止激活态左侧使用彩色条（如 `#3b82f6`）。
- 禁止 hover 时改变背景色。
- 禁止圆角。

---

### 6.2 卡片/入口

**DOM 结构：**

```html
<div class="card">
  <h3 class="card-title">卡片标题</h3>
  <p class="card-desc">卡片描述文字</p>
</div>
```

**CSS：**

```css
.card {
  border: 1px solid var(--hairline);
  padding: 24px;
  border-radius: 0;
  background: transparent; /* 无背景色变化 */
  transition: border-color 0.15s ease;
  cursor: pointer;
}

.card:hover {
  border-color: var(--hairline-hover); /* hover 边框变亮 */
}

.card-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 8px;
}

.card-desc {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0;
}
```

**禁止：**
- 禁止 hover 时改变背景色。
- 禁止阴影。
- 禁止圆角。

---

### 6.3 按钮

**两种变体：**

**A. 边框按钮（默认）：**

```css
.btn {
  display: inline-block;
  padding: 8px 16px;
  font-size: 13px;
  font-weight: 500;
  color: var(--text);
  border: 1px solid var(--hairline);
  border-radius: 4px; /* 极小圆角 */
  background: transparent;
  cursor: pointer;
  transition: border-color 0.15s ease, color 0.15s ease;
}

.btn:hover {
  border-color: var(--hairline-hover);
  color: var(--accent-hover);
}
```

**B. 填充按钮（主行动）：**

```css
.btn-primary {
  display: inline-block;
  padding: 8px 16px;
  font-size: 13px;
  font-weight: 500;
  color: var(--bg); /* 反色文字 */
  border: 1px solid var(--text);
  border-radius: 4px;
  background: var(--text);
  cursor: pointer;
  transition: background 0.15s ease, color 0.15s ease;
}

.btn-primary:hover {
  background: var(--accent-hover);
  border-color: var(--accent-hover);
}
```

**禁止：**
- 禁止 pill 形状（圆角 ≥ 999px）——本系统允许极小圆角（4px）或完全直角。
- 禁止阴影。
- 禁止渐变背景。

---

### 6.4 输入框

**DOM 结构：**

```html
<div class="field">
  <label class="field-label">标签</label>
  <input type="text" class="input" placeholder="请输入...">
</div>
```

**CSS（无边框型，只留底线）：**

```css
.field {
  margin-bottom: 24px;
}

.field-label {
  display: block;
  font-size: 11px;
  font-weight: 500;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 8px;
}

.input {
  width: 100%;
  padding: 8px 0;
  font-size: 15px;
  color: var(--text);
  background: transparent;
  border: none;
  border-bottom: 1px solid var(--hairline);
  outline: none;
  transition: border-color 0.15s ease;
  font-family: inherit;
}

.input:focus {
  border-bottom-color: var(--text-secondary);
}

.input::placeholder {
  color: var(--text-muted);
}
```

**禁止：**
- 禁止完整的边框包围（如 `border: 1px solid` 四边）。
- 禁止背景色变化（包括 focus 时）。
- 禁止圆角。

---

### 6.5 Hero 区块

**DOM 结构：**

```html
<section class="hero">
  <h1 class="hero-title">工作台</h1>
  <p class="hero-subtitle">极简、克制、专注。</p>
</section>
```

**CSS：**

```css
.hero {
  padding: 96px 0;
  /* 无背景、无边框、无装饰 */
}

.hero-title {
  font-size: 48px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  margin: 0 0 16px;
}

.hero-subtitle {
  font-size: 18px;
  font-weight: 400;
  color: var(--text-secondary);
  margin: 0;
}
```

**禁止：**
- 禁止背景色、背景图、渐变背景。
- 禁止装饰性线条或几何图形。
- 禁止阴影。

---

### 6.6 文件列表项

**DOM 结构：**

```html
<div class="list">
  <div class="list-item">
    <span class="list-item-name">文档.pdf</span>
    <span class="list-item-meta">2.3 MB · 昨天</span>
  </div>
  <div class="list-item">
    <span class="list-item-name">笔记.md</span>
    <span class="list-item-meta">12 KB · 3天前</span>
  </div>
</div>
```

**CSS：**

```css
.list-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 0;
  border-bottom: 1px solid var(--hairline);
  cursor: pointer;
  transition: color 0.15s ease;
}

.list-item:hover .list-item-name {
  color: var(--accent-hover); /* 文字变亮 */
}

.list-item-name {
  font-size: 15px;
  color: var(--text);
  transition: color 0.15s ease;
}

.list-item-meta {
  font-size: 13px;
  color: var(--text-secondary);
}
```

**禁止：**
- 禁止 hover 时改变背景色。
- 禁止左侧彩色条。

---

### 6.7 折叠头

**DOM 结构：**

```html
<details class="accordion">
  <summary class="accordion-summary">
    <span class="accordion-icon">→</span>
    <span class="accordion-label">折叠标题</span>
  </summary>
  <div class="accordion-content">
    折叠内容...
  </div>
</details>
```

**CSS：**

```css
.accordion-summary {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 0;
  font-size: 13px;
  font-weight: 500;
  color: var(--text-secondary);
  cursor: pointer;
  list-style: none;
  transition: color 0.15s ease;
  border-bottom: 1px solid var(--hairline);
}

.accordion-summary::-webkit-details-marker {
  display: none;
}

.accordion-summary:hover {
  color: var(--text);
}

.accordion-icon {
  font-size: 13px;
  transition: transform 0.15s ease;
}

.accordion[open] .accordion-icon {
  transform: rotate(90deg);
}

.accordion-content {
  padding: 16px 0;
  font-size: 15px;
  color: var(--text);
}
```

---

### 6.8 抽屉头部和列表

**DOM 结构：**

```html
<div class="drawer">
  <div class="drawer-header">
    <h2 class="drawer-title">详情</h2>
    <button class="drawer-close">
      <svg><!-- X 图标 --></svg>
    </button>
  </div>
  <div class="drawer-list">
    <div class="drawer-list-item">项目 1</div>
    <div class="drawer-list-item">项目 2</div>
  </div>
</div>
```

**CSS：**

```css
.drawer-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--hairline);
  margin-bottom: 16px;
}

.drawer-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
}

.drawer-close {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  transition: color 0.15s ease;
}

.drawer-close:hover {
  color: var(--text);
}

.drawer-list-item {
  padding: 12px 0;
  font-size: 14px;
  border-bottom: 1px solid var(--hairline);
  transition: color 0.15s ease;
}

.drawer-list-item:hover {
  color: var(--accent-hover);
}
```

---

### 6.9 待办项

**DOM 结构：**

```html
<label class="todo">
  <input type="checkbox" class="todo-check">
  <span class="todo-box"></span>
  <span class="todo-text">完成设计规范</span>
</label>
```

**CSS：**

```css
.todo {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 0;
  cursor: pointer;
  font-size: 15px;
  transition: color 0.15s ease;
}

.todo:hover .todo-text {
  color: var(--accent-hover);
}

.todo-check {
  display: none;
}

.todo-box {
  width: 16px;
  height: 16px;
  border: 1.5px solid var(--hairline);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: border-color 0.15s ease;
  flex-shrink: 0;
}

.todo-check:checked + .todo-box {
  border-color: var(--text);
}

.todo-check:checked + .todo-box::after {
  content: "";
  width: 8px;
  height: 8px;
  background: var(--text);
  display: block;
}

.todo-check:checked ~ .todo-text {
  color: var(--text-muted);
  text-decoration: line-through;
}
```

**禁止：**
- 禁止 hover 时改变背景色。
- 禁止彩色勾选标记。

---

### 6.10 星标收藏

**DOM 结构：**

```html
<button class="star-btn" aria-label="收藏">
  <svg class="icon-star" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
    <polygon points="12 2 15 9 22 9 16 14 18 21 12 17 6 21 8 14 2 9 9 9"/>
  </svg>
</button>
```

**CSS：**

```css
.star-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 4px;
  transition: color 0.15s ease;
}

.star-btn:hover {
  color: var(--text);
}

.star-btn.active {
  color: var(--text);
}

.icon-star {
  width: 18px;
  height: 18px;
}
```

**禁止：**
- 禁止填充星标（如 `fill: gold`）。
- 禁止 hover 时改变背景色。

---

## 7. 图标规范

### 7.1 风格定义

- **形式**：stroke-only（描边-only），无填充。
- **线宽**：1.5px（小图标）至 2px（大图标）。
- **线端**：butt 或 round。
- **连接**：round 或 miter。
- **颜色**：继承 `currentColor`，跟随文字颜色变化。
- **禁止**：渐变、多色、填充、阴影、背景圆底。

### 7.2 尺寸表

| 尺寸 | 值 | 使用场景 |
|------|-----|----------|
| 小 | 16px | 按钮内、列表前缀、输入框后缀 |
| 中 | 20px | 导航项、卡片内 |
| 大 | 24px | 空状态、Hero 装饰、独立操作按钮 |

### 7.3 常用图标列表

| 图标 | SVG 路径特征 | 用途 |
|------|-------------|------|
| 文件夹 | 矩形 + 顶部标签 | 文件目录 |
| 星标 | 五角星 | 收藏/标记 |
| 文件 | 矩形 + 折角 | 文档 |
| 应用 | 四个小方块 | 应用入口 |
| 链接 | 链环 | 外链 |
| 箭头 | 单线箭头 | 导航、展开 |
| 搜索 | 圆 + 斜线 | 搜索框 |
| 主题 | 太阳/月亮 | 主题切换 |
| 添加 | 加号 | 新建 |
| 删除 | 叉号 | 删除 |
| 拖拽手柄 | 六点或三线 | 排序拖拽 |
| 外部链接 | 箭头 + 矩形缺口 | 外部链接 |

### 7.4 SVG 模板规范

```html
<svg
  width="20"
  height="20"
  viewBox="0 0 24 24"
  fill="none"
  stroke="currentColor"
  stroke-width="1.5"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  <!-- 路径 -->
</svg>
```

**规则：**
- 必须设置 `fill="none"`。
- 必须使用 `stroke="currentColor"` 以继承父级颜色。
- 必须包含 `stroke-width`（1.5 或 2）。
- 建议包含 `stroke-linecap="round"` 和 `stroke-linejoin="round"` 使端点更柔和。

---

## 8. 交互规范

### 8.1 过渡动画标准

```css
/* 全局过渡基准 */
* {
  transition: color 0.15s ease, border-color 0.15s ease;
}
```

- **时长**：0.15s（150ms）。
- **缓动**：`ease`（默认）。
- **可过渡属性**：仅 `color`、`border-color`、`opacity`、`transform`。
- **禁止过渡**：`background-color`、`box-shadow`、`width`、`height`、`margin`。

### 8.2 Hover 行为

| 元素类型 | Hover 行为 |
|----------|-----------|
| 文字链接 | 颜色变亮（`--text` → `--accent-hover`），可选出现下划线。 |
| 卡片/列表项 | 边框变亮（`--hairline` → `--hairline-hover`），文字变亮。 |
| 按钮（边框） | 边框变亮，文字变亮。 |
| 按钮（填充） | 背景反转变亮（深色模式下更白）。 |
| 图标按钮 | 图标颜色变亮。 |
| 输入框 | 底线颜色变亮（focus 时）。 |

**统一禁止**：任何元素的 hover 都禁止改变 `background-color`。

### 8.3 激活态规则

| 元素 | 激活态表现 |
|------|-----------|
| 侧边栏导航 | 文字 `--text` + 左侧 2px 细线 `--text`。 |
| 按钮（填充） | 背景 `--text` + 文字 `--bg`。 |
| 按钮（边框） | 边框 `--text` + 文字 `--text`。 |
| Tab 标签 | 文字 `--text` + 底部 1px 线 `--text`。 |

### 8.4 拖拽排序视觉反馈

```css
.drag-placeholder {
  border-top: 2px solid var(--text); /* 线条指示位置 */
  background: none; /* 无背景变化 */
}

.dragging {
  opacity: 0.5; /* 唯一允许的视觉效果 */
}
```

- 拖拽时：目标位置用 **2px 水平线** 指示，禁止背景变色或阴影。
- 被拖拽项：仅允许 `opacity: 0.5`。

### 8.5 空状态样式

```html
<div class="empty">
  <svg class="icon-large"><!-- 线条图标 --></svg>
  <p class="empty-title">暂无内容</p>
  <p class="empty-desc">点击上方按钮添加第一个项目。</p>
</div>
```

```css
.empty {
  padding: 96px 0;
  text-align: center;
  color: var(--text-muted);
}

.empty-title {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-secondary);
  margin: 16px 0 8px;
}

.empty-desc {
  font-size: 14px;
  margin: 0;
}
```

- 空状态使用大图标（24px）+ 标题 + 说明，无背景色、无边框。

---

## 9. 主题切换

### 9.1 CSS 变量切换机制

在 `<html>` 或 `<body>` 上设置 `data-theme` 属性：

```html
<html data-theme="dark">
  <!-- 深色模式（默认） -->
</html>

<html data-theme="light">
  <!-- 浅色模式 -->
</html>
```

CSS 通过属性选择器覆盖变量：

```css
:root {
  /* 深色模式变量（默认） */
  --bg: #0d0d0d;
  --text: #e8e8e8;
  /* ... */
}

[data-theme="light"] {
  --bg: #ffffff;
  --text: #111111;
  /* ... */
}
```

### 9.2 深浅色对应关系表

| 语义 | 深色 | 浅色 |
|------|------|------|
| 背景 | `#0d0d0d` | `#ffffff` |
| 文字 | `#e8e8e8` | `#111111` |
| 次要文字 | `#777777` | `#666666` |
| 弱化文字 | `#444444` | `#aaaaaa` |
| 细线 | `#2a2a2a` | `#e0e0e0` |
| 细线 hover | `#444444` | `#999999` |
| 强调 | `#e8e8e8` | `#111111` |
| 强调 hover | `#ffffff` | `#000000` |

---

## 10. 代码示例

### 10.1 完整 CSS 变量定义

```css
:root {
  --bg: #0d0d0d;
  --surface: #111111;
  --text: #e8e8e8;
  --text-secondary: #777777;
  --text-muted: #444444;
  --hairline: #2a2a2a;
  --hairline-hover: #444444;
  --accent: #e8e8e8;
  --accent-hover: #ffffff;
  --font-base: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif;
  --radius-sm: 4px;
  --radius-none: 0px;
}

[data-theme="light"] {
  --bg: #ffffff;
  --surface: #fafafa;
  --text: #111111;
  --text-secondary: #666666;
  --text-muted: #aaaaaa;
  --hairline: #e0e0e0;
  --hairline-hover: #999999;
  --accent: #111111;
  --accent-hover: #000000;
}
```

### 10.2 关键组件 CSS 代码片段

```css
/* ========== 侧边栏 ========== */
.sidebar {
  width: 240px;
  flex-shrink: 0;
  position: fixed;
  height: 100vh;
  border-right: 1px solid var(--hairline);
  padding: 32px 24px;
}

.nav-item {
  display: block;
  padding: 10px 16px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  border-left: 2px solid transparent;
  transition: color 0.15s ease, border-color 0.15s ease;
}

.nav-item:hover { color: var(--text); }
.nav-item.active { color: var(--text); border-left-color: var(--text); }

/* ========== 卡片 ========== */
.card {
  border: 1px solid var(--hairline);
  padding: 24px;
  border-radius: var(--radius-none);
  background: transparent;
  transition: border-color 0.15s ease;
  cursor: pointer;
}

.card:hover { border-color: var(--hairline-hover); }

/* ========== 按钮 ========== */
.btn {
  display: inline-block;
  padding: 8px 16px;
  font-size: 13px;
  font-weight: 500;
  color: var(--text);
  border: 1px solid var(--hairline);
  border-radius: var(--radius-sm);
  background: transparent;
  cursor: pointer;
  transition: border-color 0.15s ease, color 0.15s ease;
}

.btn:hover { border-color: var(--hairline-hover); color: var(--accent-hover); }

.btn-primary {
  color: var(--bg);
  background: var(--text);
  border-color: var(--text);
}

.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); }

/* ========== 输入框 ========== */
.input {
  width: 100%;
  padding: 8px 0;
  font-size: 15px;
  color: var(--text);
  background: transparent;
  border: none;
  border-bottom: 1px solid var(--hairline);
  outline: none;
  transition: border-color 0.15s ease;
  font-family: inherit;
}

.input:focus { border-bottom-color: var(--text-secondary); }

/* ========== 列表项 ========== */
.list-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 0;
  border-bottom: 1px solid var(--hairline);
  cursor: pointer;
  transition: color 0.15s ease;
}

.list-item:hover .list-item-name { color: var(--accent-hover); }
```

### 10.3 HTML 结构模板（完整 Section）

```html
<!DOCTYPE html>
<html data-theme="dark">
<head>
  <meta charset="UTF-8">
  <title>工作台</title>
  <style>
    :root { /* ... CSS 变量 ... */ }
    [data-theme="light"] { /* ... 浅色覆盖 ... */ }
    /* ... 全局样式 ... */
  </style>
</head>
<body>
  <aside class="sidebar">
    <nav class="sidebar-nav">
      <a href="#" class="nav-item active">仪表盘</a>
      <a href="#" class="nav-item">文件</a>
      <a href="#" class="nav-item">收藏</a>
    </nav>
  </aside>

  <main class="main">
    <section class="hero">
      <h1 class="hero-title">工作台</h1>
      <p class="hero-subtitle">极简、克制、专注。</p>
    </section>

    <section class="section">
      <h2 class="section-title">快捷入口</h2>
      <div class="card-grid">
        <div class="card">
          <h3 class="card-title">文件管理</h3>
          <p class="card-desc">查看和管理所有文件。</p>
        </div>
        <div class="card">
          <h3 class="card-title">收藏夹</h3>
          <p class="card-desc">你标记的重要内容。</p>
        </div>
      </div>
    </section>
  </main>
</body>
</html>
```

### 10.4 JavaScript 主题切换代码

```javascript
function toggleTheme() {
  const html = document.documentElement;
  const current = html.getAttribute('data-theme') || 'dark';
  const next = current === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  localStorage.setItem('theme', next);
}

// 初始化
const saved = localStorage.getItem('theme') || 'dark';
document.documentElement.setAttribute('data-theme', saved);
```

---

## 11. 文件组织

### 11.1 单文件 HTML 代码结构建议

```html
<!DOCTYPE html>
<html data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>页面标题</title>
  <style>
    /* 1. CSS 变量 (:root + [data-theme="light"]) */
    /* 2. Reset 与基础样式 */
    /* 3. 布局（sidebar, main, drawer） */
    /* 4. 组件（nav, card, btn, input, list, hero, accordion, todo, star） */
    /* 5. 工具类（text-muted, mb-1, mb-2 等） */
    /* 6. 响应式 */
  </style>
</head>
<body>
  <!-- 结构按 DOM 顺序排列 -->
</body>
</html>
```

### 11.2 CSS 组织顺序

| 顺序 | 内容 | 说明 |
|------|------|------|
| 1 | CSS 变量 | `:root` 和 `[data-theme="light"]` 放在最前。 |
| 2 | Reset | `* { box-sizing: border-box; margin: 0; }` 等最小重置。 |
| 3 | 基础 | `body` 字体、背景、颜色。 |
| 4 | 布局 | `.sidebar`, `.main`, `.drawer`, `.card-grid`。 |
| 5 | 组件 | 按字母顺序或依赖顺序排列组件。 |
| 6 | 工具类 | 间距、文字颜色等原子类。 |
| 7 | 响应式 | `@media` 放在最后，覆盖上游样式。 |

---

## 附录：快速检查清单

开发新页面前，逐条确认：

- [ ] 是否使用 CSS 变量定义所有颜色？
- [ ] 是否禁用了所有 `box-shadow`？
- [ ] 是否禁用了所有 `background-color` 的 hover 变化？
- [ ] 是否使用 `border` 或 `opacity` 作为唯一的 hover 手段？
- [ ] 图标是否全部为 `stroke-only`、`fill="none"`？
- [ ] 是否使用了 `border-radius: 0`（卡片/容器）或 `4px`（按钮）？
- [ ] 是否保持了极端留白（section 间距 ≥ 48px）？
- [ ] 是否使用了 Inter + 系统字体栈？
- [ ] 过渡动画是否只使用了 `color`、`border-color`、`opacity`？
- [ ] 是否支持 `data-theme="light"` 切换？

---

> 本文档为工作台 UI 设计规范的权威参考。所有新页面开发必须遵循本规范。如有冲突，以本文档为准。
