---
version: alpha
name: workbench-design-system
description: 个人工作台（本地 · 零账号）的设计系统规范。极简线条风、纯黑画布、hairline 分隔、2px 近直角、单一蓝色强调、无投影无渐变。本文件是新增功能页 / 组件时的唯一设计规范基准，其他 agent 应严格引用这里的 token 与组件，不要凭记忆写死色值或尺寸。

colors:
  bg: "#000000"               # 主背景：纯黑（不是深灰 #1d1d1f 之类）
  bg-light: "#ffffff"         # 浅色模式主背景
  surface: "#0a0a0a"          # 抬升表面：抽屉背景，比主区亮一档
  surface-light: "#fafafa"    # 浅色模式抬升表面
  text: "#ffffff"             # 主文字（标题、正文、图标默认色）
  text-light: "#000000"       # 浅色模式主文字
  muted: "#666666"            # 次要文字：副标题、卡片 meta、区块标题
  muted-light: "#888888"      # 更弱文字：eyebrow、footer、路径
  hairline: "#333333"         # 所有边框 / 分隔线（深色模式默认）
  hairline-hover: "#555555"   # hover 时边框变亮一档
  hairline-light: "#e0e0e0"   # 浅色模式边框
  hairline-light-hover: "#cccccc"
  primary: "#4285f4"          # 蓝色强调：星标选中、聚焦点缀、链接（唯一强调色）
  primary-light: "#1967d2"    # 浅色模式蓝色强调
  radius: "2px"               # 全局圆角（近乎直角）
  radius-pill: "20px"         # 仅抽屉「← 文件夹」返回胶囊使用

typography:
  display-lg:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 52px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -0.5px
  display-md:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 26px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  title-md:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-lg:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: -0.3px
  body-md:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-eyebrow:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 2.5px
  caption-soft:
    fontFamily: "-apple-system, PingFang SC, Microsoft YaHei, Segoe UI, sans-serif"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 2px
  md: 2px
  lg: 2px
  xl: 2px
  pill: 20px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 48px

components:
  sidebar:
    width: 240px
    background: "{colors.bg}"
    padding: 32px 24px 20px
  nav-item:
    color: "{colors.muted}"
    typography: "{typography.caption}"
    padding: 10px 0
    gap: 12px
  nav-item-active:
    color: "{colors.text}"
    indicator: "::before, left:-24px (sidebar edge), width:1px, height:20px, bg {colors.text}"
  capture-input:
    color: "{colors.muted-light}"
    typography: "{typography.body-md}"
    borderBottom: "1px {colors.hairline}"
    placeholder: "速记…按回车存入待办"
  page-title:
    typography: "{typography.display-lg}"
    color: "{colors.text}"
  eyebrow:
    typography: "{typography.caption-eyebrow}"
    color: "{colors.muted}"
    textTransform: uppercase
  entry-card:
    background: "{colors.bg}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.md}"
    padding: 20px
  launch-card:
    background: "{colors.bg}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  star-toggle:
    size: 24px
    color: "{colors.muted}"
    color-active: "{colors.primary}"
  drawer:
    width: 420px
    background: "{colors.surface}"
    borderLeft: "1px {colors.hairline}"
    padding: 32px 28px
  drawer-back:
    color: "{colors.muted-light}"
    typography: "{typography.caption}"
    border: "1px {colors.hairline}"
    rounded: "{rounded.pill}"
    padding: 6px 14px
  drawer-close:
    size: 18px
    color: "{colors.muted}"
    background: transparent
    border: none
  file-row:
    gap: 12px
    padding: 14px 0
    borderBottom: "1px {colors.hairline}"
  launcher-input:
    typography: "{typography.body-lg}"
    color: "{colors.text}"
    borderBottom: "1px {colors.hairline}"
  todo-input:
    typography: "{typography.body-lg}"
    color: "{colors.text}"
    borderBottom: "1px {colors.hairline}"
  todo-item:
    gap: 12px
    padding: 14px 0
    borderBottom: "1px #222222"
  todo-check:
    size: 16px
    border: "1px {colors.hairline}"
  add-card:
    border: "1px dashed {colors.hairline}"
    rounded: "{rounded.md}"
    color: "{colors.muted}"
    background: "transparent"
    note: "若用原生 <button> 实现，必须显式重置 background/border/font-family，否则浏览器默认 buttonface 会在深色模式下呈现浅灰"
---

## 中文速查：这些英文 Token 是什么意思

这一段是给人看的解释。上面的英文 key 不建议直接改成中文，因为 AI 和代码更容易识别 `primary`、`bg`、`entry-card` 这类稳定命名。你可以把它们理解成“设计变量名”：左边是名字，右边是具体设计值。

### colors：颜色系统

```yaml
colors:
  bg: "#000000"               # 主背景：整个页面最底层，纯黑（刻意非深灰）
  bg-light: "#ffffff"         # 浅色模式主背景
  surface: "#0a0a0a"          # 抬升表面：抽屉背景，比主区亮一档
  surface-light: "#fafafa"    # 浅色模式抬升表面
  text: "#ffffff"             # 主文字：标题、正文、图标默认色
  text-light: "#000000"       # 浅色模式主文字
  muted: "#666666"            # 次要文字：副标题、卡片 meta、区块标题
  muted-light: "#888888"      # 更弱文字：eyebrow、footer、路径
  hairline: "#333333"         # 所有边框 / 分隔线（深色默认）
  hairline-hover: "#555555"   # hover 时边框变亮一档
  hairline-light: "#e0e0e0"   # 浅色模式边框
  primary: "#4285f4"          # 蓝色强调：星标、聚焦点缀、链接（唯一强调色）
  primary-light: "#1967d2"    # 浅色模式蓝色强调
  radius: "2px"               # 全局圆角（近乎直角）
  radius-pill: "20px"         # 仅抽屉返回胶囊使用
```

### typography：字体系统

| Token | 中文意思 | 什么时候用 |
|---|---|---|
| `display-lg` | 超大页面标题 | 每个 Tab 的 hero 主标题（如「项目资料」52px） |
| `display-md` | 中大标题 | 抽屉标题、区块大标题（26px） |
| `title-md` | 中号标题 | 文件夹入口卡名称（16px） |
| `title-sm` | 小号标题 | 启动卡名称、文件行名称（15px） |
| `body-lg` | 大号正文 | 启动器 / 待办 速记输入框（22px） |
| `body-md` | 标准正文 | 卡片 meta、说明文字（13px） |
| `caption` | 导航文字 | 侧栏导航项、品牌字（14px） |
| `caption-eyebrow` | 区块小标签 | 区块标题（11px 大写 + 2.5px 字距） |
| `caption-soft` | 弱提示文字 | footer、路径、时间（11px） |

字体统一为无衬线栈：`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`，中文优先 PingFang SC / 微软雅黑。本系统**不使用衬线展示字体**，与 Claude 那套 slab-serif 方向相反——我们走的是极简线条 / 工程克制路线。

### rounded：圆角系统

| Token | 值 | 什么时候用 |
|---|---|---|
| `xs` / `sm` / `md` / `lg` / `xl` | 全部 2px | 所有卡片、输入框、tab——统一近乎直角 |
| `pill` | 20px | **仅**抽屉「← 文件夹」返回胶囊 |
| `full` | 9999px | 头像 / 图标按钮（若有） |

> 圆角铁律：除抽屉返回胶囊外，全站圆角都是 2px。任何 8px / 12px / 16px 大圆角都算偏离。

### spacing：间距系统

| Token | 值 | 常见用途 |
|---|---|---|
| `xxs` | 4px | 图标与文字之间 |
| `xs` | 8px | 紧凑元素 |
| `sm` | 12px | 导航项 gap、卡片内部小间距 |
| `md` | 16px | 入口网格 gap、卡片内边距最小单位 |
| `lg` | 24px | 区块内次间距 |
| `xl` | 32px | 抽屉内边距、卡片内边距 |
| `xxl` | 48px | 大留白 |
| `section` | 48px | 区块之间 hairline 分隔的上下留白 |

### components：组件系统

| Token | 中文意思 |
|---|---|
| `sidebar` | 左侧固定导航栏（240px） |
| `nav-item` / `nav-item-active` | 导航项 / 选中态（左侧 1px 竖线 + 文字变白） |
| `capture-input` | 侧栏底部常驻速记输入（全局 capture） |
| `page-title` | Tab 主标题（52px） |
| `eyebrow` | 区块小标签（11px 大写） |
| `entry-card` | 文件夹入口卡 |
| `launch-card` | 启动卡（软件 / 网址） |
| `star-toggle` | 收藏星标切换 |
| `drawer` | 右侧文件抽屉（420px，默认展开） |
| `drawer-back` | 抽屉返回胶囊（唯一 pill） |
| `drawer-close` | 抽屉极简关闭线条（无边框无底色） |
| `file-row` | 抽屉内文件行 |
| `launcher-input` | 启动页统一启动器输入 |
| `todo-input` | 待办速记输入 |
| `todo-item` / `todo-check` | 待办项 / 勾选框 |
| `add-card` | 虚线添加占位卡 |

## 概览

个人工作台是一个**本地、零账号**的效率入口：打开即用，目标是「快速工作 + 查看文件」。界面语言是**极简线条（Swiss 极简的工程克制版）**——和 Claude 那套奶油色 + 衬线编辑感正好相反：我们刻意用纯黑画布、发丝级 hairline 分隔、2px 近直角、单一蓝色强调，全程**无投影、无渐变、无拟物**。

品牌张力来自**黑 + 发丝灰线 + 一点蓝**：大面积纯黑让内容呼吸，hairline 在黑底上做层级（而不是用卡片阴影），蓝色只在星标选中、聚焦态、链接这类「需要被注意一下」的地方出现。这是一种安静、工具感、不抢戏的界面。

整体骨架是三栏：

```
┌──────────┬──────────────────────────────┬────────────┐
│  侧边栏   │  主内容区 (main-area)         │  右侧抽屉    │
│  240px   │  padding 48 56                │  420px      │
│  导航3项  │  ── 文件夹 / 启动 / 待办 ──    │  默认展开    │
│  ──────  │                              │             │
│  速记输入  │                              │             │
│  本地·零账号│                             │             │
└──────────┴──────────────────────────────┴────────────┘
```

三种表面模式交替出现（这是本系统的节奏来源）：
1. **纯黑画布**（`{colors.bg}`）— 主区与侧栏默认底色。
2. **略亮抽屉表面**（`{colors.surface}` #0a0a0a）— 右侧抽屉，比主区亮一档，制造「浮起一层」的层次。
3. **蓝色强调点**（`{colors.primary}`）— 仅用于星标、聚焦、链接，克制使用。

**关键特征：**
- 纯黑画布（`{colors.bg}` — #000000），不是常见的深灰 #1d1d1f。黑得干脆，是这套视觉的根。
- 发丝级 hairline（`{colors.hairline}` — #333333）承担所有分隔与边框；层级**靠线和留白**，不靠阴影。
- 单一蓝色强调（`{colors.primary}` — #4285f4），克制使用。
- 全局圆角 2px（近直角），唯一例外是抽屉返回胶囊 20px pill。
- 无 box-shadow、无 gradient、无拟物；图标一律 line 风格（内联 SVG 最佳）。
- 留白哲学：区块之间 48px hairline 分隔，卡片内部 16–20px，整体呼吸但克制。

## 颜色

### 表面
- **Bg / 主背景**（`{colors.bg}` — #000000）：整个页面最底层，纯黑。
- **Surface / 抬升表面**（`{colors.surface}` — #0a0a0a）：右侧抽屉背景，比主区亮一档，制造层级。
- **Hairline**（`{colors.hairline}` — #333333）：所有分隔线、卡片边框、输入框底边线。在纯黑上像一道微微抬起的线，而不是生硬的边。
- **Hairline Hover**（`{colors.hairline-hover}` — #555555）：hover 时边框变亮一档。

### 文字
- **Text**（`{colors.text}` — #ffffff）：所有主文字、标题、图标默认色。
- **Muted**（`{colors.muted}` — #666666）：副标题、卡片 meta、区块标题（eyebrow 之外）。
- **Muted Light**（`{colors.muted-light}` — #888888）：更弱的文字，eyebrow 后的副信息、footer、文件路径。
- **Primary**（`{colors.primary}` — #4285f4）：蓝色强调，仅星标选中 / 聚焦 / 链接。

### 语义色
本系统刻意不使用 success / warning / error 多色体系。状态用**文字 + 蓝色强调 + 删除线**表达（如待办完成态：text→muted + line-through），不引入额外色相。如果未来确实需要语义色，从 `{colors.primary}` 派生，不要新增独立色相。

## 字体

### 字体家族
单一无衬线栈，中文优先本地字体：
`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`
不引入衬线展示字体、不引入外部 web 字体（Claude 那套 Copernicus/Tiempos 不适用这里）。

### 层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-lg}` | 52px | 500 | 1.1 | -0.5px | Tab hero 主标题，如「项目资料」 |
| `{typography.display-md}` | 26px | 500 | 1.2 | 0 | 抽屉标题 |
| `{typography.title-md}` | 16px | 500 | 1.4 | 0 | 文件夹入口卡名称 |
| `{typography.title-sm}` | 15px | 500 | 1.4 | 0 | 启动卡名称、文件行名称 |
| `{typography.body-lg}` | 22px | 400 | 1.3 | -0.3px | 启动器 / 待办 速记输入框 |
| `{typography.body-md}` | 13px | 400 | 1.5 | 0 | 卡片 meta、说明 |
| `{typography.caption}` | 14px | 400 | 1.4 | 0 | 侧栏导航、品牌字 |
| `{typography.caption-eyebrow}` | 11px | 500 | 1.4 | 2.5px | 区块标题（大写） |
| `{typography.caption-soft}` | 11px | 400 | 1.4 | 0 | footer、路径、时间 |

### 原则
- 展示标题用 **500** 字重（不是 700 加粗），配轻微负字距（-0.5px）。克制、不噪。
- 层级靠**字号 + 颜色（text/muted/muted-light）**拉开，不靠字重堆叠。
- 中文用 PingFang SC / 微软雅黑渲染；英文用系统无衬线。

## 布局

### 间距系统
- **基础单位：** 4px。
- **Tokens：** `xxs` 4 · `xs` 8 · `sm` 12 · `md` 16 · `lg` 24 · `xl` 32 · `xxl` 48 · `section` 48。
- **区块间留白：** `{spacing.section}`（48px），上下各 48px + 一道 hairline，形成杂志式分节。
- **卡片内部留白：** 入口卡 20px，启动卡 16–20px，抽屉 32px。

### 网格与容器
- **侧边栏：** 固定 240px（`min-width:240px`），不滚动内容区跟随。
- **主内容区：** `flex:1`；`overflow-y:auto`；`padding:48px 56px`。
- **入口网格：** `repeat(auto-fill, minmax(240px, 1fr))`，gap 16px。常用入口为 8 个，抽屉打开时主区收窄，正好排成 2 行 × 4 列。
- **右侧抽屉（覆盖式浮层）：** `position:fixed` 右侧 420px、`z-index:100`、`transform:translateX(100%)→0` 滑入；背景 `{colors.surface}`、左 1px hairline、`padding:32 28`。展开时**盖住主内容区右侧 420px**（当前定稿实现，已与用户确认保持现状），进入页面**默认展开「项目资料」**。左侧总览不被重排挤开，而是被浮层覆盖——这是有意为之，不要自行改回挤开式。

### 留白哲学
纯黑画布 + 发丝线 + 48px 区块留白，形成安静的工具感节奏。区块之间用明确的 hairline（不是只靠距离），避免去盒化后内容糊成一片。这与早期「只靠距离分块」的失败尝试不同——那版在深色背景下所有内容融成一坨。

## 层级与深度

| Level | Treatment | Use |
|---|---|---|
| Flat | 无边框、无阴影 | 页面主区、侧栏主体 |
| Hairline | 1px `{colors.hairline}` | 所有卡片边框、输入框底边线、区块分隔线 |
| Surface drawer | `{colors.surface}` 背景（比主区亮一档） | 右侧抽屉，制造「浮起一层」 |
| Blue accent | `{colors.primary}` 小面积 | 星标选中、聚焦态、链接 |

层级哲学：**只用色块（黑 vs 略亮黑）和 hairline 线，绝不用阴影**。深度来自纯黑与 #0a0a0a 的对比，以及右侧抽屉的抬升感。任何 `box-shadow` 都是偏离。

## 形状

### 圆角尺度

| Token | Value | Use |
|---|---|---|
| `xs` / `sm` / `md` / `lg` / `xl` | 2px | 全站统一圆角（近乎直角） |
| `pill` | 20px | **仅**抽屉「← 文件夹」返回胶囊 |
| `full` | 9999px | 头像 / 圆形图标按钮（若有） |

> 圆角铁律重复强调：除抽屉返回胶囊外，全站 2px。不要出现 8/12/16px 大圆角卡片。

### 图标与插画
- 图标一律 **line 风格**（1.5px stroke），内联 SVG 最佳；原型中曾用 lucide + fontawesome CDN，开发时应改为内联 SVG 或统一图标库，避免 3 个 CDN 依赖。
- 不使用摄影、不使用写实插画、不使用渐变填充图标。

**图标尺寸表：**

| 尺寸 | 值 | 使用场景 |
|---|---|---|
| 小 | 16px | 折叠头、卡片内星标、列表前缀 |
| 中 | 18–20px | 导航项图标、抽屉关闭 ✕、文件行图标 |
| 大 | 22–24px | 侧栏常驻速记前缀、启动器/待办输入框前缀、空状态 |

所有图标 `stroke-only`、`fill="none"`、`stroke-width:1.5`、`stroke="currentColor"`，线端 round。除抽屉返回胶囊（pill 20px）外无圆角容器包裹图标。

## 动效与过渡

- **时长：** 全局 0.15s（150ms），抽屉滑入 0.2s。
- **缓动：** `ease`。
- **可过渡属性：** 仅 `color`、`border-color`、`opacity`、`transform`。
- **禁止过渡：** `background-color`、`box-shadow`、`width`、`height`、`margin`、`padding`。
- 全局过渡基准：`* { transition: color 0.15s ease, border-color 0.15s ease; }`。
- 拖拽反馈：被拖拽项仅 `opacity:0.5`；落点用 2px 水平线指示，禁止背景变色或阴影。

## 组件

### 侧边栏（sidebar）
固定 240px，背景 `{colors.bg}`，右侧 1px hairline 分隔，padding `32 24 20`。自上而下：品牌字「工作台」（13px muted-light，letter-spacing 1px，距导航 48px）→ 3 个导航项（文件夹 / 启动 / 待办，各带 line 图标，14px muted，hover→text）→ `margin-top:auto` 把底部推到底：常驻速记输入（仅底边线，13px，placeholder「速记…按回车存入待办」）→ footer（左「本地 · 零账号」11px muted，右 sun 主题图标 14px，hover→text）。

**导航选中态（`nav-item-active`）：** 文字变 `{colors.text}` + **左侧 1px 竖线**（通过 `::before`，`left:-24px` 贴侧栏最左边缘、`top:50%` 居中、`width:1px`、`height:20px`、色 `{colors.text}`——注意竖线在侧栏外缘，不是 nav 文字左侧）。**不是背景填充、不是药丸、不是左边框加粗**——这是本系统相对早期版本最核心的视觉修正。

### 主内容区 · 三 Tab

**文件夹 Tab（默认页）** 垂直流：
1. eyebrow「最近打开」（11px 大写 2.5px 字距 muted）。
2. Hero（去盒化纯文字）：eyebrow「继续上次」+ 主标题「项目资料」52px/500 + meta「12 项 · 今天 14:32 修改」13px muted + path「F:\workbench\projects」12px #444 + 描边按钮「打开 →」（仅 1px hairline 边框，无填充，hover 边框→text）。
3. hairline 分隔（margin 48px 0）。
4. 区块「常用入口」→ `entry-card` 网格，**上限 8 个**；卡片右上星标（选中变蓝）。
5. hairline 分隔。
6. 折叠「全部入口 →」（展开未收藏 + 末尾虚线「+ 添加入口」卡）。

**启动 Tab：**
1. 启动器输入框（22px，仅底边线，placeholder「打开软件或输入网址，回车启动…」）。
2. 区块「常用软件」→ `launch-card` 网格，上限 5 个。
3. 折叠「全部软件 →」。
4. hairline 分隔。
5. 区块「常用网址」→ 上限 5 个。
6. 折叠「全部网址 →」。

**待办 Tab：**
1. 速记输入框（22px，仅底边线）。
2. 清单 `todo-item`：拖拽手柄（默认隐藏，hover 显）+ 16px 勾选框 + 15px 文本 + 删除 ✕（hover 显）；完成态删除线 + 变灰；底边线 #222（比 hairline 更暗）。
3. 状态行「N 项待办 · M 项已完成」11px muted。

### 右侧抽屉（drawer）— 覆盖式浮层
机制：`position:fixed; right:0; width:420px; height:100vh; z-index:100`，`transform:translateX(100%)`（收起）→ `translateX(0)`（展开，0.2s ease 滑入），盖住主区右侧 420px。背景 `{colors.surface}`、左 1px hairline、`padding:32 28`，进入页面**默认展开「项目资料」**。
内部：头部行（左「← 文件夹」胶囊返回 `pill` 20px / 右极简 ✕ 线条无边框无底色，点击热区应 ≥32px）→ 标题 26px → 副标题 13px muted → hairline → 文件列表（图标 + 名称 + 时间靠右）。

### 空状态

- 待办清单为空时：居中一行 muted 提示（如「还没有记录，上面那行随手写一句就好」），无背景、无边框、不堆图标。
- 折叠区展开为空时：一行 muted 提示（如「在上方点 ☆ 加入常用」），不画空卡片。
- 空状态一律用文字 + 弱化色，不引入插画、不引入彩色。

## 该做与不该做

### Do
- 以纯黑 `{colors.bg}` 为基底。深灰会破坏这套视觉的根。
- 所有分隔、边框用 `{colors.hairline}`（#333333）。层级靠线 + 留白，不靠阴影。
- 蓝色 `{colors.primary}` 只用于星标、聚焦、链接；其他强调不要另起色相。
- 圆角全站 2px；唯一 pill 是抽屉返回胶囊。
- 图标用 line 风格内联 SVG。
- 新页面遵循「eyebrow 区块标题 + 内容块 + 48px hairline 分隔」的节奏。
- 复用现有组件 token（`entry-card` / `launch-card` / `drawer` / `todo-item`），不要从零发明。

### Don't
- 不要加 box-shadow / 渐变 / 拟物。
- 不要大圆角卡片（8/12/16px）。
- 不要把导航选中做成背景填充 / 药丸 / 加粗左边框——必须是细竖线 + 文字变白。
- 不要把强调色用成多种色相（不要绿/红/橙状态色）。
- 不要引入衬线展示字体或外部 web 字体。
- 不要把收藏上限统一：文件夹常用 = 8，软件/网址常用 = 5。
- 抽屉不做挤开式重排——当前定稿为**覆盖式浮层**（fixed + z-index 滑入，盖住主区右侧 420px）。这跟用户早期「不遮挡」探索相反，但已确认以本版为准；除非 PM 后续拍板改挤开式，不要自行改回。
- 不要使用 `rgba()` 透明度模拟层级——保持全部不透明色值，层级靠 `bg`/`surface` 色阶与 hairline 线表达。
- 任何场景字号不得低于 `11px`（`caption-soft` 已是最小）。
- 不要使用 `font-weight:100/200` 的过细字重（中文屏显发虚）；最细用 400。

## 响应式行为

> 本版为桌面优先原型，移动端断点尚未正式定义。以下为**建议方向**，开发新页面时应先与 PM 确认。

| Name | Width | Key Changes（建议） |
|---|---|---|
| Mobile | < 768px | 侧栏可折叠为汉堡；抽屉改为全宽或底部 sheet；入口网格 1–2 列 |
| Tablet | 768–1024px | 入口网格 2–3 列；抽屉宽度可降至 360px |
| Desktop | ≥ 1024px | 完整三栏，抽屉 420px 默认展开 |

触控目标：导航项、入口卡整卡可点（远大于 44px）；抽屉关闭 ✕ 虽为 18px 线条，但点击热区应放大到 ≥ 32px。待办拖拽当前仅桌面 HTML5 drag，触屏需补 touch 拖拽或上/下移动按钮。

## 新功能页开发范式（其他 agent 照此执行）

当需要新增一个功能页 / 二级视图时，严格按以下步骤，引用上面的 token 与组件，**不要凭记忆写死值**。

1. **确定入口位置**
   - 若是顶层的全新模块 → 在侧栏 `nav-item` 列表追加一项（line 图标 + 文案），选中态自动套用 `nav-item-active`（左侧 1px 竖线 + 文字变白）。
   - 若是某入口下的内容 → 走右侧 `drawer` 承载，复用 `file-row` / 自定义行组件，不要新建独立页面。

2. **页面骨架**
   - 主内容区沿用 `padding:48px 56px`；新页第一屏放 `page-title`（52px）+ `eyebrow` 副标题。
   - 内容块之间用 `border-top:1px hairline` + `margin:48px 0` 分节（参考文件夹 Tab 的区块节奏）。

3. **复用组件**
   - 列表/入口 → `entry-card` 或 `launch-card`（按内容性质选）。
   - 输入 → `launcher-input` / `todo-input`（仅底边线风格）。
   - 收藏/标记 → `star-toggle`（蓝色选中）。
   - 弹层/详情 → `drawer`（挤开式，不用遮罩）。

4. **token 引用规则**
   - 颜色一律用 CSS 变量（`var(--bg)` / `var(--hairline)` / `var(--primary)` …），**禁止内联 hex**。
   - 字号/字重引用 `typography.*`，间距引用 `spacing.*`，圆角引用 `rounded.*`。
   - 深色优先；若需浅色，整套 token 经 `--light` 变体翻转，不单独写第二套样式表。

5. **不破坏全局能力**
   - 侧栏底部 `capture-input` 是**全局常驻速记**，任何新页都不得移除或遮挡它。
   - 主题切换（sun 图标）会整套翻转 token，新组件必须只依赖 token、不写死颜色，才能正确响应深浅切换。

6. **验收**
   - 新页完成后，按下方「验收清单」逐条比对；重点确认：纯黑底、hairline 分隔、2px 圆角（除抽屉胶囊）、单一蓝、无阴影渐变、导航选中为细竖线。

## 迭代指南

1. 一次只关注一个组件。引用它的 YAML key，例如 `{component.entry-card}`、`{component.drawer}`。
2. 组件变体（`-active`、`-hover`、`-disabled`）作为 `components:` 里的独立条目存在（如 `nav-item` / `nav-item-active`）。
3. 尽量使用 `{token.refs}`，不要直接内联 hex 色值。
4. 不要记录 hover 细节到组件默认值里；只记录默认态和 Active 态（hover 统一走 `hairline-hover`）。
5. 圆角 2px 是铁律，新增组件不得擅自放大圆角。
6. 单一蓝 `#4285f4` 是三位一体（黑 + 发丝灰线 + 一点蓝）之一，不要引入第四种色相。
7. 如果不确定如何强调，优先用「文字变白 + 蓝色点缀」，而不是加边框阴影或新颜色。

## 已知缺口

- **浅色模式**已定义 token（`*-light`），但未做完整视觉验收，开发时需对照深色逐项确认浅色表现。
- **移动端响应式**断点未正式定义，上面「建议方向」需 PM 拍板后再固化。
- **拖拽排序**仅桌面 HTML5 drag 生效，触屏未适配（需补 touch 或上/下按钮）。
- 原型中图标用 lucide + fontawesome **三个 CDN 依赖**，生产应替换为内联 SVG 或统一图标库。
- 抽屉默认展开内容固定为「项目资料」，真实数据接入后需改为动态路由。
- 收藏上限（文件夹 8 / 软件网址 5）当前为前端常量，接入后端后需与存储策略对齐。
- 动画/过渡已纳入规范（见「动效与过渡」）：全局 0.15s ease、仅 color/border-color/opacity/transform，抽屉滑入 0.2s。新组件须遵守，不得引入时长 >0.3s 或位移型动画。
- CSS 组织顺序建议：变量（`:root` + `[data-theme="light"]`）→ reset → 基础（body 字体/背景）→ 布局（sidebar/main/drawer）→ 组件（按依赖）→ 工具类 → 响应式 `@media`（最后）。新页面开发应沿用此顺序，便于其他 agent 维护。
