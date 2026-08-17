# 个人工作台 · UI 还原交付文档（mira2_v2 定稿版）

> 本文档用于将 `mira2_v2.html` 这一版界面完整交付给 PM / 开发，作为 UI 还原的**唯一视觉与交互基准**。
> 原型文件：`F:\workbench\ui\mira2_v2.html`（请勿覆盖，用作像素比对基准）。
> 配套演进版本（仅供回溯，非本次目标）：`mira2.html`、`app_merged_launch_v2/v3/v4.html`。

---

## 0. 阅读与验收方式（PM 先读这段）

1. **以原型为基准**：所有尺寸、颜色、间距都从 `mira2_v2.html` 提取，开发完成后用该文件做 A/B 对照截图。
2. **深色优先**：第一版交付以**深色模式**为准，浅色模式为可切换的副形态（token 见 §2）。
3. **风格铁律**：纯线条图标、hairline 分隔、直角（圆角 2px 近乎直角）、单蓝强调色、**无投影、无渐变、无拟物**。任何卡片阴影/圆角胶囊滥用都算偏离。
4. **验收用 §7 清单逐项打勾**，逐条对照原型截图。

---

## 1. 整体布局骨架

```
┌──────────────┬──────────────────────────────────┬──────────────┐
│              │  主内容区 (main-area)              │  右侧抽屉     │
│   侧边栏     │  padding: 48 56                    │  (drawer)    │
│   240px      │  ── 文件夹 / 启动 / 待办 三 Tab     │  420px       │
│              │                                    │  默认展开     │
│  导航 3 项   │                                    │              │
│              │                                    │              │
│  ──────────  │                                    │              │
│  速记输入    │                                    │              │
│  本地·零账号 │                                    │              │
└──────────────┴──────────────────────────────────┴──────────────┘
```

- **app-shell**：`display:flex`；`height:100vh`；`width:100%`；不滚动。
- **侧边栏**：固定 `240px`（`min-width:240px`）；右侧 `1px` hairline 分隔；`padding:32 24 20`。
- **主内容区**：`flex:1`；`overflow-y:auto`；`padding:48px 56px`；**抽屉打开时 `padding-right` 从 56 变 476**（让出右侧 420 + 间距）。
- **右侧抽屉**：`position:fixed`；`top:0; right:0`；`width:420px`；`height:100vh`；默认 `transform:translateX(100%)` 隐藏，**进入页面即自动打开「项目资料」**。

---

## 2. 设计 Token（必须 1:1 还原）

### 深色（主 · 第一版交付标准）
| Token | 值 | 用途 |
|---|---|---|
| `--bg` | `#000000` | 页面/主区背景（**纯黑**，非深灰） |
| `--surface` | `#0a0a0a` | 抽屉背景（比主区略亮一档） |
| `--text` | `#ffffff` | 主文字 |
| `--muted` | `#666666` | 次要文字、区块标题 |
| `--muted-light` | `#888888` | eyebrow、footer 文字 |
| `--hairline` | `#333333` | 所有分隔线、边框 |
| `--hairline-hover` | `#555555` | hover 时边框色 |
| `--primary` | `#4285f4` | 蓝色强调（星标选中、聚焦态点缀） |
| `--radius` | `2px` | 全局圆角（近乎直角） |

### 浅色（副形态，可切换）
`--bg:#ffffff` · `--surface:#fafafa` · `--text:#000000` · `--muted:#999999` · `--muted-light:#666666` · `--hairline:#e0e0e0` · `--hairline-hover:#cccccc` · `--primary:#1967d2`

### 通用
- **字体栈**：`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`（无衬线，中文优先 PingFang/雅黑）。
- **滚动条**：宽 `4px`，thumb = `--hairline` 色，圆角 `2px`；其余区域隐藏滚动条。
- **图标**：line 风格（原型用 lucide + fontawesome CDN；**开发建议改为内联 SVG 或统一图标库，避免 3 个 CDN 依赖**）。

---

## 3. 侧边栏（固定 240px）

| 元素 | 规格 |
|---|---|
| 品牌字「工作台」 | 13px · `muted-light` · letter-spacing 1px · margin-bottom 48px |
| 导航项（3 个） | 间距 gap 12px · padding 10px 0 · 14px · `muted`；hover → `text` |
| 导航图标 | 18px 宽槽 · 15px 字号（lucide） |
| **选中态** | 文字 `text` + **左侧 1px 竖线**（left:-24px, width:1px, height:20px, bg `text`）**不是背景填充、不是左边框加粗** |
| 导航项 | 文件夹(folder) / 启动(rocket) / 待办(check-square) |
| 底部「速记输入」 | `margin-top:auto` 顶到底部；仅底边线 `border-bottom:1px hairline`；13px；placeholder「速记…按回车存入待办」 |
| 底部 footer | 左右分布：`本地 · 零账号`（11px muted）｜主题切换按钮（sun 图标 14px，muted，hover→text） |

> ⚠️ 关键：导航选中态是**细竖线 + 文字变亮**，不是药丸/背景高亮。这是本版相对早期版本的核心视觉修正。

---

## 4. 主内容区 · 三个 Tab

### 4.1 文件夹 Tab（默认页）
垂直流，自上而下：

1. **区块标题「最近打开」**：11px · 大写 · letter-spacing 2.5px · `muted` · margin-bottom 12px。
2. **Hero（去盒化，纯文字）**：
   - eyebrow「继续上次」13px `muted-light`
   - 主标题「项目资料」**52px · weight 500** · line-height 1.1 · `text`
   - meta「12 项 · 今天 14:32 修改」13px `muted`
   - path「F:\workbench\projects」12px `#444444` · margin-bottom 20px
   - 按钮「打开 →」：仅 1px hairline 边框 · 13px · padding 8px 20px · `--radius` · hover 边框→`text`（**无填充、无背景**）
3. **分隔线**：`border-top:1px hairline` · margin 48px 0。
4. **区块「常用入口」**：同上区块标题样式。
   - 网格 `entry-grid`：`repeat(auto-fill, minmax(240px,1fr))` · gap 16px。
   - 卡片 `entry-card`：1px hairline 边框 · `--radius` · padding 20px · 右上角绝对定位星标（14px，选中态 `primary`）。
   - 卡内：名称 16px weight 500 + meta 13px `muted`（如「文件夹 · 12 项 · 今天」）。
   - **上限 8 个收藏**（见 §6 规则）。
5. **分隔线**（48px 0）。
6. **折叠入口「全部入口 →」**：13px `muted` · margin-top 24px · 点击展开（文案变「收起全部入口 ↑」）。
   - 展开区同 `entry-grid`，内容为**未收藏**入口 + 末尾一张虚线「+ 添加入口」卡（点击 `alert` 占位）。

> ⚠️ 本版相对早期：常用入口从 5 → **8 个**；Hero 从带底色卡片改为**纯文字去盒化**；分隔从"距离"改为明确的 hairline 线。

### 4.2 启动 Tab
1. **启动器输入框**：22px · 仅底边线 · margin-bottom 48px · placeholder「打开软件或输入网址，回车启动…」（居中靠左、无框）。
2. **区块「常用软件」** → `entry-grid`（同卡片规格，名称 15px + desc 12px `muted`）。上限 5 个。
3. 折叠「全部软件 →」（逻辑同文件夹）。
4. **分隔线**。
5. **区块「常用网址」** → `entry-grid`。上限 5 个。
6. 折叠「全部网址 →」。

> ⚠️ 启动卡比文件夹卡略紧凑（padding 16px 20px、名称 15px），不要和文件夹卡用同一字号。

### 4.3 待办 Tab
1. **速记输入框**：22px · 仅底边线 · margin-bottom 32px · placeholder「随手记，回车即存…」。
2. **清单 `todo-item`**：flex · gap 12px · padding 14px 0 · 底边线 `1px #222222`（深色比 hairline 更暗一档）。
   - 左：拖拽手柄 `⋮⋮`（12px `muted`，默认 opacity 0，hover 显 1）。
   - 勾选框 16px · 1px hairline 边框 · 选中显示 `✓`（`checked` 态）。
   - 文本 15px `text`；完成态 `line-through` + `muted`。
   - 右：删除 `✕`（14px，hover 显 1，hover→`text`）。
3. **状态行**：11px `muted` · margin-top 24px · 如「3 项待办 · 1 项已完成」。

---

## 5. 右侧抽屉（Drawer）

| 属性 | 值 |
|---|---|
| 定位 | `fixed` · `top:0; right:0` · `width:420px` · `height:100vh` |
| 背景 | `--surface` (#0a0a0a) · 左 `1px hairline` 分隔 |
| 动效 | `transform:translateX(100%)`→`0` · `transition:0.2s` · `z-index:100` |
| 内边距 | `32px 28px` · `flex column` · `overflow-y:auto` |
| **默认状态** | 进入页面 **自动打开「项目资料」**（hero 标题/路径对应） |

**内部结构（自上而下）**：
1. **头部行**（flex space-between，margin-bottom 24px）：
   - 左「← 文件夹」胶囊返回：1px hairline 边框 · **radius 20px（唯一圆角药丸）** · padding 6px 14px · 12px `muted-light`。
   - 右「关闭 ✕」：极简线条图标 18px · `muted` · 透明背景 · hover→`text`（**无边框、无按钮底色**，契合"不要 UI 感明显的按钮"要求）。
2. 标题「项目资料」26px weight 500 · margin-bottom 4px。
3. 副标题「12 项 · 最近修改 今天」13px `muted` · margin-bottom 24px。
4. 分隔线 `1px hairline` · margin `0 0 16px`。
5. **文件列表**：每行 flex gap 12px · padding 14px 0。
   - 图标（file-text，15px `muted`）· 名称 14px `text`（hover→`#cccccc`）· 时间 12px `muted` 靠右。

---

## 6. 功能与交互规则（验收必含）

| # | 功能 | 行为基准 |
|---|---|---|
| F1 | Tab 切换 | 点击侧栏导航切换；切换时**自动关闭抽屉** |
| F2 | 主题切换 | 点击 sun 图标切换 dark/light（token 整套翻转） |
| F3 | 文件夹收藏 | 点卡片右上星标切换收藏；**收藏上限 8 个**，超出 `alert('常用入口最多保留 8 个')` |
| F4 | 折叠全部入口 | 点击「全部入口 →」展开/收起未收藏列表 |
| F5 | 添加入口 | 全部入口区末尾虚线卡，点击 `alert('添加入口功能（模拟）')` |
| F6 | 抽屉打开 | 点任意入口卡 → 抽屉滑入、主区右移；标题/副标题/文件列表对应 |
| F7 | 抽屉关闭 | 点 ✕ 或「← 文件夹」→ 抽屉滑出、主区还原 |
| F8 | 启动搜索 | 输入框回车 → `alert('启动: xxx')`（mock） |
| F9 | 软件/网址收藏 | 上限 **5 个**，超出 `alert` 对应提示 |
| F10 | 待办新增 | 待办页输入框 / 侧栏速记框 回车 → 新条目入列（侧栏框回车后 placeholder 闪「已记 ✓」1.2s） |
| F11 | 待办勾选/删除 | 点勾选框切换完成（删除线）；hover 显删除 ✕ |
| F12 | 待办拖拽排序 | **顺序即优先级**：拖拽重排，无标记无表单；拖拽中 opacity 0.4 |

> ⚠️ 注意上限差异：**文件夹常用 = 8**，**软件/网址常用 = 5**。这是本版刻意的区分，不要统一成同一个数。

---

## 7. 验收清单（PM / QA 逐项打勾）

### A. 整体与 Token
- [ ] 页面背景为纯黑 `#000000`（非深灰）；抽屉背景 `#0a0a0a`
- [ ] 所有分隔线/边框为 `#333333` hairline；hover 边框 `#555555`
- [ ] 强调蓝为 `#4285f4`；星标选中、聚焦点缀用此色
- [ ] 全局圆角 2px（近乎直角）；**除抽屉返回胶囊（20px）外无大圆角**
- [ ] 全站**无 box-shadow、无渐变、无拟物**
- [ ] 字体为指定无衬线栈；中文优先 PingFang/雅黑
- [ ] 滚动条 4px、hairline 色、圆角 2px

### B. 侧边栏
- [ ] 宽度固定 240px，右侧 1px 分隔线
- [ ] 品牌字「工作台」13px muted-light，距导航 48px
- [ ] 3 个导航项：文件夹 / 启动 / 待办，各带 line 图标
- [ ] **选中态 = 左侧 1px 竖线 + 文字变白**（非背景填充）
- [ ] 底部「速记…按回车存入待办」仅底边线输入
- [ ] footer：左「本地 · 零账号」、右 sun 主题图标

### C. 文件夹 Tab
- [ ] 「最近打开」区块标题：11px 大写 2.5px 字距
- [ ] Hero 纯文字去盒化：eyebrow / 52px 主标题 / meta / 12px path / 描边按钮「打开 →」
- [ ] 区块间用 hairline 分隔线（margin 48px 0）
- [ ] 常用入口 8 张卡片，网格 `minmax(240px,1fr)` gap 16px
- [ ] 卡片右上星标，选中变蓝；点星可取消/收藏
- [ ] 「全部入口 →」可展开，含虚线「+ 添加入口」
- [ ] 点入口卡 → 抽屉打开

### D. 启动 Tab
- [ ] 顶部 22px 启动器输入框（仅底边线），placeholder 正确
- [ ] 常用软件 / 常用网址 两个区块，各自带「全部 →」折叠
- [ ] 启动卡名称 15px + desc 12px，上限 5 个
- [ ] 两区块间有 hairline 分隔

### E. 待办 Tab
- [ ] 22px 速记输入框（仅底边线）
- [ ] 清单项：拖拽手柄 + 16px 勾选框 + 15px 文本 + 删除 ✕
- [ ] 完成态删除线 + 变灰；hover 显手柄/删除
- [ ] 底边线比主 hairline 更暗（#222222）
- [ ] 底部状态行「N 项待办 · M 项已完成」
- [ ] 拖拽可重排，顺序保持为优先级

### F. 抽屉
- [ ] 固定右侧 420px，进入页面**默认打开「项目资料」**
- [ ] 打开时主内容区右移（padding-right 476px），抽屉不遮挡左侧
- [ ] 头部：左胶囊「← 文件夹」+ 右极简 ✕ 线条（无边框无底色）
- [ ] 标题 26px、副标题 13px、hairline 分隔、文件列表（图标+名称+时间）
- [ ] 关闭后主区还原

### G. 交互与边界
- [ ] Tab 切换自动关抽屉
- [ ] 主题切换整套 token 翻转正常
- [ ] 文件夹收藏到 8 个后再加 → 弹「最多保留 8 个」
- [ ] 软件/网址收藏到 5 个后再加 → 弹对应提示
- [ ] 侧栏速记回车 → 入待办 + placeholder 闪「已记 ✓」

---

## 8. 与早期版本的关键差异（开发/PM 注意，避免还原错旧版）

| 维度 | 早期版（v2/v3/v4、app_merged 系） | 本版 mira2_v2 |
|---|---|---|
| 侧栏导航选中 | 左边框 3px 高亮 / 药丸背景 | **左侧 1px 细竖线 + 文字变白** |
| 文件夹 Hero | 渐变大卡片 / 大标题式去盒 | **纯文字去盒化**（52px 标题 + 描边按钮，无底色） |
| 常用入口数量 | 5 个 | **8 个** |
| 右侧抽屉 | 点击才出现 / 默认隐藏 | **固定默认展开「项目资料」** |
| 抽屉关闭按钮 | 返回胶囊为主 | **加极简 ✕ 线条**（透明无框） |
| 圆角 | 8–16px 或更圆 | **全局 2px（近直角）** |
| 配色 | 灰底 #1d1d1f / 蓝 #4d94e0 等多档 | **纯黑 #000 / 蓝 #4285f4** |
| 整体气质 | 杂志留白 / 卡片化混用 | **极简线条 · hairline · 零装饰** |

---

## 9. 交付物清单
- 原型基准：`F:\workbench\ui\mira2_v2.html`
- 本文档：`F:\workbench\ui\mira2_v2_UI交付文档.md`
- 回溯版本（非目标）：`mira2.html`、`app_merged_launch_v2/v3/v4.html`

> 开发完成后，请将实现截图与 `mira2_v2.html` 并排对照，按 §7 清单逐条确认，未达标项回到对应 § 修正。
