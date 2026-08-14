---
version: v1.1
name: workbench-design-system-zh
description: 个人工作台（Workbench）UI 设计系统。瑞士国际主义（Swiss / International Typographic Style）取向的极简本地控制台——**深色画布为默认（第一版基准）**、严格栅格、左对齐、hairline 分隔、锐角矩形、单一交互蓝、无装饰阴影/渐变。本文档采用 Claude 设计系统的组织范式（YAML token + 中文速查 + 组件 + 布局 + 响应式 + Do/Don't），但视觉 token 全部替换为工作台已定的瑞士体系。术语与范围以 `docs/PRD-v1.md`、`docs/design-agent-brief.md`、`CONTEXT.md` 为准。
---

## 概览

个人工作台是一个**纯本地、零账号、零云**的启动控制台，把本机高频操作收敛成一屏「顶部 Tab + 卡片墙」：打开文件夹/笔记、拉起软件、开网址、管待办。用户只关心两类心智——「打开东西」和「跟踪事情」。

> **🔒 模式决策（第一版基准）**：本设计系统的**默认表面是深色模式**，浅色模式为可选反相。所有默认 token（`canvas` / `surface` / `ink` / `muted` / `hairline` / `primary`）直接等于深色值；浅色值通过 `-light` 后缀引用（见 Colors）。后续开发 1:1 还原时**默认渲染深色**，无需显式 `[data-theme="dark"]`。浅色仅作为可切换的备选，不预先渲染。

本设计系统的核心氛围来自**瑞士国际主义 + 深色基底**：

- **深色画布**（`{colors.canvas}` — #1d1d1f）搭配**反白墨色文字**（`{colors.ink}` — #f5f5f7）。深色降低视觉刺激、适合长时间高频使用的本地工具，也让 hairline 与单一蓝更跳。
- **单一交互蓝**（`{colors.primary}` — #4d94e0，深色提亮版）。仅在选中态、主 CTA、完成态、激活下划线出现——克制到只此一色。规范原品牌蓝为 #0066cc，在深色底上提亮为 #4d94e0 以保证对比可读（浅色模式回退 `#primary-light` 即 #0066cc）。
- **深一阶表面**（`{colors.surface}` — #26262a）。用于次级表面（分组底带、浅分区），比画布深一级，制造轻微分层而不靠阴影。
- **hairline 1px 边框**（`{colors.hairline}` — #38383d）。卡片、输入框、分割线全部用这一种细线，绝不用装饰阴影。
- **锐角矩形**：卡片与面板 `cornerRadius: 0`。圆角只保留给胶囊按钮与图标按钮（9999px）。这是与多数 SaaS 卡片（12px 圆角）最显性的区别，也是 Swiss 的硬约束。
- **Inter 全局字体**：标题 SemiBold（600）带负字距，正文 Regular（400），标签 Medium（500）。**本系统不使用衬线展示字体**——这是相对 Claude 暖色编辑感路线的主动取舍（见下方「字体原则」）。
- **大量留白 + 严格栅格 + 左对齐**：信息靠空白和字重建立层级，而非颜色和装饰。

> **风格取舍声明（为何不照抄参考文档的视觉）**：被参考的 Claude 设计系统采用「奶油底 + 珊瑚色 + Copernicus 衬线标题」的编辑感路线。工作台已通过 PRD / brief / 项目记忆明确锁定瑞士国际主义（白底/深色 + 单一蓝 + Inter + 锐角）。两者是不同设计语言。本文档**只借用其文档结构与写法严谨度**，视觉 token 一律以工作台既有约定为准。不要在本系统里引入珊瑚色、奶油色、衬线标题或深海军蓝表面——那会破坏已定的品牌一致性。深色基底是 2026-08-14 由用户拍板的第一版基准，浅色仅作可切换备选。

**关键特征（深色为准）：**

- 深色画布（`{colors.canvas}` — #1d1d1f）搭配反白墨色文字（`{colors.ink}` — #f5f5f7）。
- 单一交互蓝（`{colors.primary}` — #4d94e0）：只出现在选中 Tab 下划线、主 CTA、待办完成勾选、激活态。其余一律墨/灰。
- 锐角矩形卡片（`cornerRadius: 0`）+ 1px hairline 边框，无阴影、无渐变。
- 胶囊按钮（9999px）：蓝色实心主 CTA + 描边次级。
- Inter 字体，标题 SemiBold 负字距；图标一律内联 SVG，不用 emoji。
- 顶部 Tab 栏（4 个：文件夹 / 软件 / 网址 / 待办）替代侧栏多层级——规避「工程系统感」。

**两种表面模式（页面内交替，默认深色）：**

1. **深色画布**（`{colors.canvas}` — #1d1d1f）— **默认页面底色（第一版基准）**。
2. **深一阶表面**（`{colors.surface}` — #26262a）— 次级表面、分组底带、浅分区。
3. **浅色模式表面**（`{colors.canvas-light}` / `{colors.surface-light}`）— 通过 `[data-theme="light"]` 切换，仅反相明度，不改结构。

## 颜色

### 品牌色与强调色

- **Primary / 交互蓝**（`{colors.primary}` — #4d94e0）：工作台唯一强调色（深色基底提亮版）。用于选中 Tab 下划线、主 CTA 背景、待办完成勾选块、链接/激活文字。除胶囊按钮与下划线外，不在其他元素随意涂蓝。
- **Primary Active**（`{colors.primary-active}` — #6aa6e6）：按钮按下/hover 时的更亮变体。
- **On Primary**（`{colors.on-primary}` — #ffffff）：蓝按钮上的文字色。
- **品牌原蓝**：`{colors.primary-light}` — #0066cc。这是规范的原始品牌蓝，仅在浅色模式（`[data-theme="light"]`）下作为 `#primary` 的替代值使用，保证浅底上的品牌一致性。

### 表面（Dark 默认 / 第一版基准）

- **Canvas**（`{colors.canvas}` — #1d1d1f）：默认页面底色。近黑，刻意不走纯黑，更柔和有层次。
- **Surface**（`{colors.surface}` — #26262a）：深一阶次级表面。分组底带、浅分区背景、卡片在深色画布上的对比参照。
- **Hairline**（`{colors.hairline}` — #38383d）：1px 边框色。卡片边框、分割线、输入框描边、次级按钮描边。比浅色 hairline 更深，避免深色底上发灰。

### 文字（反白）

- **Ink**（`{colors.ink}` — #f5f5f7）：所有标题与主要文字。反白，略微偏离纯白，更柔和。
- **Muted**（`{colors.muted}` — #9a9aa0）：副标题、卡片元信息、说明文字、未选中 Tab 文字、分组标签。
- **On Primary**（`{colors.on-primary}` — #ffffff）：蓝按钮上的文字。

### 表面（Light 浅色模式 / 可选反相）

通过 `[data-theme="light"]` 切换，仅反相明度，结构不变：

- **Canvas Light**（`{colors.canvas-light}` — #ffffff）：浅色模式页面底色。
- **Surface Light**（`{colors.surface-light}` — #f5f5f7）：浅色模式 parchment 次级表面。
- **Ink Light**（`{colors.ink-light}` — #1d1d1f）：浅色模式主文字（近黑）。
- **Muted Light**（`{colors.muted-light}` — #7a7a7a）：浅色模式次级文字。
- **Hairline Light**（`{colors.hairline-light}` — #e0e0e0）：浅色模式边框。
- **Primary Light**（`{colors.primary-light}` — #0066cc）：浅色模式品牌蓝（规范原值）。
- **Primary Active Light**（`{colors.primary-active-light}` — #0052a3）：浅色模式蓝按下态。

### 语义色（克制使用）

- **Done / 完成**：复用 `{colors.primary}`（蓝勾选块），不引入独立绿色——保持单一强调色原则。
- **Danger / 删除**：`{colors.danger}` — #c64545（仅待办删除确认等少数危险操作，参考 Claude 错误色）。非必须，YAGNI。

```yaml
colors:
  # ── Dark（默认 / 第一版基准，无需 data-theme）──
  canvas: "#1d1d1f"          # 页面底色：深色模式页面最底层背景（近黑）
  surface: "#26262a"         # 深一阶次级表面：分组底带、浅分区背景
  ink: "#f5f5f7"             # 主文字色：标题、重要文字（反白）
  muted: "#9a9aa0"           # 弱化文字色：副标题、卡片元、未选中 Tab、标签
  hairline: "#38383d"        # 细边框色：卡片边框、分割线、输入框/次级按钮描边
  primary: "#4d94e0"         # 交互蓝（深色提亮版）：选中下划线、主 CTA、完成态、激活文字（唯一强调色）
  primary-active: "#6aa6e6"  # 交互蓝按下/hover 提亮态
  on-primary: "#ffffff"      # 蓝按钮上的文字色

  # ── Light（[data-theme="light"] 可选反相）──
  canvas-light: "#ffffff"    # 浅色模式页面底色（纯白）
  surface-light: "#f5f5f7"   # parchment 次级表面（分组底带/浅分区）
  ink-light: "#1d1d1f"       # 浅色模式主文字（近黑墨）
  muted-light: "#7a7a7a"     # 浅色模式次级文字
  hairline-light: "#e0e0e0"  # 浅色模式边框
  primary-light: "#0066cc"   # 浅色模式品牌蓝（规范原值）
  primary-active-light: "#0052a3"  # 浅色模式蓝按下态
  danger: "#c64545"          # 危险/删除（极少，YAGNI）
```

### 中文速查：颜色 Token

```yaml
colors:
  canvas: "#1d1d1f"          # 页面底色（深色，默认）
  surface: "#26262a"         # 深一阶次级表面（分组底带/浅分区）
  ink: "#f5f5f7"             # 主文字色（反白）
  muted: "#9a9aa0"           # 弱化文字色（副标题/元信息/未选中 Tab）
  hairline: "#38383d"        # 细边框色（1px hairline）
  primary: "#4d94e0"         # 交互蓝（深色提亮版，唯一强调色）
  primary-active: "#6aa6e6"  # 交互蓝按下态
  on-primary: "#ffffff"      # 蓝按钮文字
  canvas-light: "#ffffff"    # 浅色模式底色
  surface-light: "#f5f5f7"   # 浅色模式次级表面
  ink-light: "#1d1d1f"       # 浅色模式主文字（近黑）
  muted-light: "#7a7a7a"     # 浅色模式次级文字
  hairline-light: "#e0e0e0"  # 浅色模式边框
  primary-light: "#0066cc"   # 浅色模式品牌蓝
  primary-active-light: "#0052a3"  # 浅色模式蓝按下态
  danger: "#c64545"          # 危险/删除（极少）
```

## 字体

### 字体家族

本系统**全局使用 Inter**（或系统人文感无衬线兜底 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`）。**不使用衬线展示字体**。深色基底下 Inter 的反白渲染同样清晰，无需换字体。

> **取舍说明**：被参考的 Claude 系统用 Copernicus/Tiempos 衬线做展示标题（编辑感、文学感）。工作台走 Swiss 路线——Swiss 的核心是几何/人文无衬线与负字距的网格秩序，衬线标题会把它拉向「营销/编辑」而非「工具」。因此本系统展示标题同样用 Inter，靠 **SemiBold（600）+ 负字距** 建立层级，而非衬线。这是相对参考文档的主动偏离，已在 PRD/brief 锁定。

### 层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.page-title}` | 32px | 600 | 1.1 | -0.5px | 各 Tab 主标题，如「文件夹」「待办」 |
| `{typography.panel-title}` | 21px | 600 | 1.2 | -0.3px | 面板/区块标题，如「今日任务」「最近项目」 |
| `{typography.group-label}` | 12px | 500 | 1.4 | 1px | 分组标签（工作/笔记/书签），大写感靠字距 |
| `{typography.card-title}` | 15px | 400 | 1.4 | 0 | 卡片入口名（文件夹/软件/网址条目） |
| `{typography.card-meta}` | 13px | 400 | 1.4 | 0 | 卡片元信息（文件夹·12 项 / 已安装 / URL） |
| `{typography.body}` | 14px | 400 | 1.55 | 0 | 副标题、说明文字、Tab 栏右侧状态 |
| `{typography.button}` | 15px | 400 | 1.0 | 0 | 标准按钮文字 |
| `{typography.nav-tab}` | 15px | 400（激活 600） | 1.4 | 0 | 顶部 Tab 文字；激活态转 SemiBold + 蓝 |
| `{typography.caption}` | 12px | 500 | 1.4 | 0 | 徽章、待办分组标签 |

### 原则

展示/标题字号使用 **SemiBold（600）+ 负字距**（-0.3 到 -0.5px）。正文保持 **Regular（400）**，标签/强调用 **Medium（500）**。字体全局 Inter，不在任何地方换衬线。负字距是 Swiss 标题的关键，缺少会让标题松散、不像工具。深色基底下标题反白（ink），层级靠字重与负字距建立，不靠颜色。

```yaml
typography:
  page-title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.5px
  panel-title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 21px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.3px
  group-label:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 1px
  card-title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  card-meta:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  button:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: 0
  nav-tab:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
```

## 形状（圆角）

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 4px | 待办勾选方块、小内联控件 |
| `{rounded.sm}` | 6px | 输入框、次级内联元素（少用） |
| `{rounded.md}` | 8px | 输入框（如待办新增输入） |
| `{rounded.pill}` | 9999px | 胶囊按钮、徽章、图标按钮（深色切换） |
| `{rounded.full}` | 9999px | 头像、圆形图标按钮 |
| **锐角（无 token）** | **0** | **卡片、面板、内容容器强制 `cornerRadius: 0`** |

> **硬约束**：卡片与面板一律锐角矩形（`cornerRadius: 0`）。圆角只出现在胶囊按钮、徽章、图标按钮。不要给卡片 8–12px 圆角——那是多数 SaaS 的做法，会破坏 Swiss 的棱角秩序。深色基底上锐角 card + 深一阶边框 + 内边距留白，层次比浅色更利落。

```yaml
rounded:
  xs: 4px
  sm: 6px
  md: 8px
  pill: 9999px
  full: 9999px
  # 卡片 / 面板：cornerRadius 0（锐角矩形，不进 rounded 表）
```

## 间距

基础单位 4px。卡片墙内边距 `{spacing.lg}`（24px），主区外边距 `{spacing.xxl}`（48px），模块间留白 `{spacing.xl}`（32px）。

```yaml
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px
```

## 组件

### 顶部结构

**`top-bar`** — 固定每 Tab 顶部。高度 56px，背景 `{colors.canvas}`（深色），底部 1px `{colors.hairline}`。左侧品牌字标「工作台」（Inter 600，ink），右侧状态文字「本地 · 零账号」（Inter 400，muted）。无侧栏。

**`tab-bar`** — 顶部 Tab 行。高度 48px，背景 `{colors.canvas}`，底部 1px `{colors.hairline}`。左对齐排列 4 个 Tab（文件夹 / 软件 / 网址 / 待办），Tab 间距 `{spacing.xl}`（32px）。未选中 Tab 文字 `{colors.muted}`（400）；选中 Tab 文字 `{colors.ink}`（600）+ 底部 2px `{colors.primary}` 下划线（`tab-active`）。

**`tab-active`** — 选中态：文字转 ink + SemiBold，底部 2px 蓝下划线锚定当前模块。

### 按钮

**`button-primary`** — 蓝色实心胶囊 CTA。背景 `{colors.primary}`（#4d94e0），文字 `{colors.on-primary}`（白），字体 `{typography.button}`，内边距 0 12px×20px（高 40px），圆角 `{rounded.pill}`（9999px）。激活态 `button-primary-active` 转 `{colors.primary-active}`（#6aa6e6）。用途：新建入口 / 添加软件 / 添加书签 / 新建任务。

**`button-secondary`** — 描边胶囊次级（深色表面）。背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.hairline}` 描边，高 40px，圆角 `{rounded.pill}`。用途：管理分组 / 次级操作。

**`icon-button`** — 圆形图标按钮（如深色模式切换）。背景 `{colors.canvas}`，1px `{colors.hairline}` 描边，圆角 `{rounded.full}`，尺寸 40×40，图标用 ink 色（内联 SVG）。

### 卡片与容器（锐角矩形 + hairline）

**`entry-card`（文件夹 / 软件 / 网址通用）** — 入口卡片墙的基本单元。尺寸 280×104，背景 `{colors.canvas}`，1px `{colors.hairline}` 边框，`cornerRadius: 0`，内边距 `{spacing.lg}`（20px），内部纵向：24px 内联 SVG 图标（ink）+ 卡片名（`{typography.card-title}`，ink）+ 卡片元（`{typography.card-meta}`，muted）。整卡可点击 = 打开/拉起；hover 仅边框转 primary 或轻微底色变化（转 `{colors.surface}`），无阴影。

**`group-band`** — 分组底带。顶部放 `{typography.group-label}`（muted，1px 字距）如「工作」「笔记」「书签」，下方接卡片墙网格。分组之间留 `{spacing.xl}`（32px）。

**`card-grid`** — 卡片墙网格。横向排列，卡片宽 280，`gap: 16px`，`flexWrap`；桌面 4 列，平板 3 列，移动 1 列。左对齐、严格栅格。

### 待办列表

**`todo-row`** — 待办列表行。横向：左侧 18×18 勾选方块（`{rounded.xs}` 4px，未完描边 hairline，已完成填充 `{colors.primary}` + 白勾 SVG）+ 标题（`{typography.card-title}`，ink；完成态转 muted + 删除线）+ 右侧元信息（截止日 / 分组标签，muted）。行内边距上下 `{spacing.sm}`（14px），行间可用 hairline 细分隔（靠间距实现，不强制线）。

**`todo-input`** — 新增待办输入框。背景 `{colors.canvas}`，文字 ink，字体 `{typography.body}`，圆角 `{rounded.md}`（8px），内边距 10px×14px，高 40px，1px `{colors.hairline}` 描边；聚焦时边框转 `{colors.primary}`。

**`badge-tag`** — 待办分组标签。背景 `{colors.surface}`，文字 ink，字体 `{typography.caption}`，圆角 `{rounded.pill}`，内边距 4px×12px。

### 图标

**`icon`** — 内联 SVG，24×24，stroke 用 `{colors.ink}`，`fill: none`，`stroke-width: 1.6`。**禁止 emoji**。文件夹/文档/网址/软件各用一套极简线稿图标。

```yaml
components:
  top-bar:
    height: 56px
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    borderBottom: "1px {colors.hairline}"
  tab-bar:
    height: 48px
    backgroundColor: "{colors.canvas}"
    borderBottom: "1px {colors.hairline}"
    gap: "{spacing.xl}"
  tab-active:
    textColor: "{colors.ink}"
    fontWeight: 600
    underline: "2px {colors.primary}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    height: 40px
    padding: "0 20px"
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.pill}"
    height: 40px
    padding: "0 20px"
  icon-button:
    backgroundColor: "{colors.canvas}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.full}"
    size: 40px
  entry-card:
    width: 280px
    height: 104px
    backgroundColor: "{colors.canvas}"
    border: "1px {colors.hairline}"
    cornerRadius: 0
    padding: "{spacing.lg}"
  group-label:
    typography: "{typography.group-label}"
    textColor: "{colors.muted}"
  card-grid:
    gap: 16px
    wrap: true
  todo-row:
    backgroundColor: "{colors.canvas}"
    paddingVertical: "{spacing.sm}"
    gap: 12px
  todo-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.md}"
    height: 40px
    padding: "10px 14px"
  badge-tag:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: "4px 12px"
  icon:
    size: 24px
    stroke: "{colors.ink}"
    fill: none
    strokeWidth: 1.6
```

## 布局

### 间距系统

- 基础单位 4px。Tokens：xxs 4 · xs 8 · sm 12 · md 16 · lg 24 · xl 32 · xxl 48 · section 96。
- **主区外边距**：`{spacing.xxl}`（48px）四周。
- **模块间留白**：`{spacing.xl}`（32px）。
- **卡片内边距**：`{spacing.lg}`（20–24px）。
- **分组之间**：`{spacing.xl}`（32px）。

### 网格与容器

- **画布宽度**：1280px（桌面基准）。最大内容宽度可不封顶，主区靠 48px 外边距呼吸。
- **顶栏 + Tab 栏**：满宽，左对齐内容。
- **卡片墙网格**：桌面 4 列（卡宽 280，gap 16），平板 3 列，移动 1 列；`flexWrap`，严格左对齐。
- **待办列表**：单列纵向，行宽 `fill_container`。

### 留白哲学

深色画布、Inter 标题负字距、宽松内部留白共同形成 Swiss 的秩序感。黑色更压低视觉刺激，留白（此处是"黑"的呼吸）让反白文字与 hairline 更跳。每个模块只做一件事（打开一类东西 / 跟踪待办），信息密度刻意压低——卡片只放「名字 + 一句元信息」，不堆 KPI、不堆状态灯，以此规避「工程系统感」。主区四周 48px 留白让内容能呼吸。

## 层级与深度

| Level | Treatment | Use |
|---|---|---|
| Flat | 无阴影、无边框 | 页面主体区块、顶栏、Tab 栏 |
| Soft hairline | 1px `{colors.hairline}` | 卡片边框、分割线、输入框、次级按钮 |
| Surface band | `{colors.surface}` 背景 | 分组底带、浅分区 |
| Light surface | `{colors.canvas-light}` 背景 | 浅色模式整体反相（可选） |

**层级哲学**：先用色块（深画布 / 深一阶表面）与 hairline 建立分层，**禁止装饰阴影与渐变**。深度只来自底色对比与 1px 细线。hover 抬升仅靠边框转蓝或极轻底色变化（转 `{colors.surface}`），不加投影。深色下层次尤其干净——card 与 canvas 仅靠 #38383d hairline 与 #26262a 表面拉开。

## 该做与不该做

### Do

- 每个 Tab 都以**深色画布**为基底（默认，无需 data-theme）。近黑即品牌，不走纯黑/冷灰。
- 单一交互蓝（`{colors.primary}`）只用于选中下划线、主 CTA、完成态、激活文字。其余一律反白墨/灰。
- 卡片与面板一律锐角矩形（`cornerRadius: 0`）+ 1px hairline；圆角只给胶囊按钮/徽章/图标按钮。
- 顶部 4-Tab 切换模块，不引侧栏多层级——这是规避「工程系统感」的核心结构决策。
- 每个模块只突出一个功能；卡片只放「名字 + 一句元信息」；点击卡片即打开/拉起。
- 标题用 Inter SemiBold + 负字距（反白 ink）；图标用内联 SVG，不用 emoji。
- 主区四周 48px 留白，卡片墙左对齐严格栅格。
- 浅色模式仅反相明度（见 colors `-light` token），不改布局与组件结构。

### Don't

- 不要给卡片/面板圆角（8–12px）——锐角矩形是 Swiss 硬约束。
- 不要装饰阴影、渐变、拟物——层级只靠色块 + hairline。
- 不要引入第二强调色（珊瑚/青绿/琥珀）。工作台只有一种蓝（深色提亮版 #4d94e0，浅色回 #0066cc）。
- 不要用衬线展示标题。Inter 是品牌声音；衬线会把它拉向营销/编辑。
- 不要做 dashboard / KPI 卡 / 状态灯 / 侧栏多层级 / 花哨动画——这些是「工程系统感」来源，已被 PRD 明确排除。
- 不要硬编码第 5 个 Tab。模块与 Tab 一一对应，新增模块 = 新增 Tab。
- 不要用 CDN / 外部框架 / emoji。
- 不要超出 `docs/PRD-v1.md` §9 的范围（统一搜索、最近文件、Ctrl+K、命令入口、Obsidian 双向同步等）。

## 响应式行为

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Tab 栏横向滚动；卡片墙 1 列；主区外边距降到 `{spacing.lg}`（24px）；待办行堆叠 |
| Tablet | 768–1024px | 卡片墙 3 列；其余保持 |
| Desktop | 1024–1440px | 卡片墙 4 列（卡宽 280）；完整顶栏 + Tab 栏 |
| Wide | > 1440px | 与桌面一致，外侧留白更大 |

### 触控目标

- `{component.button-primary}` / `{component.button-secondary}` 最小 40×40px。
- `{component.icon-button}` 固定 40×40。
- `{component.entry-card}` 整卡可点击，有效区域 280×104 ≫ 44px。
- 待办勾选方块 18×18，但外扩点击热区至行高。

### 折叠策略

- Tab 栏在 < 768px 横向滚动，不收汉堡（保持「一屏直达」心智，避免隐藏导航增加层级）。
- 卡片墙通过减少列数适配（4→3→1），不缩小卡片。
- 待办列表在所有断点保持单列纵向，截止日/分组标签在窄屏换行到标题下方。

## 迭代指南

1. 一次只关注一个组件。引用它的 YAML key，例如 `{component.entry-card}`、`{component.button-primary}`。
2. 现有组件的变体（`-active`、`-light` 表面）作为 `colors:` / `components:` 里的独立条目存在。
3. 尽量使用 `{token.refs}`，不要直接内联 hex 色值（开发 1:1 还原时统一改 token 即可）。
4. 不要记录 hover 之外的花哨状态。只记录默认态与 Active/Pressed 态。
5. 标题保持 Inter SemiBold + 负字距（反白 ink）；正文 Inter Regular。这个拆分不能破坏。
6. 深色 + 单一蓝 + 锐角矩形是三位一体。不要引入第四种表面色（不要紫色卡片、不要绿色区块、不要奶油底）。默认渲染深色。
7. 如果不确定怎么强调，优先把 Inter 标题字重提到 SemiBold 或加大负字距，而不是加色/加圆角。

## 已知缺口

- 深色为默认已写入 token（默认即深色，无需 `[data-theme="dark"]`）；浅色切换交互（toggle 位置、持久化方式）由前端实现决定，本文件只给视觉 token。
- 待办「删除确认」「截止日选择器」等次级交互的精确组件样式未提取，遵循 danger token 与 todo-input 范式即可。
- 图标集（文件夹/文档/网址/软件/勾选/加号/深色切换）为内联 SVG 线稿，未做成独立 icon token 库；按 `icon` 规范现画。
- 动画/过渡时长不在本文件范围（PRD 已排除花哨动画）。
- 本文件视觉 token 已翻转**深色优先**；Ardot 画布 `PersonalWorkbench_Swiss` 与 `F:\workbench\ui\app.html` 当前仍为浅色基线，需以本文件为权威基准**重渲染为深色**（待用户拍板后执行）。

---

> 关联文档：`docs/PRD-v1.md`（范围与组件权威定义）、`docs/design-agent-brief.md`（设计 Agent 简报）、`docs/adr/0002-hub-and-spoke-modules.md`（架构决策）、`CONTEXT.md`（领域模型）。视觉基线（待重渲染为深色）：`F:\workbench\ui\app.html`、`F:\workbench\ui\Workbench_Swiss_Prototype.{png,svg}`。
