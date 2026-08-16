# 个人工作台 · 优化阶段2 UI 交付说明（qiaomu-v8 还原基准）

> **用途**：本文是给开发 PM 的「还原 + 验收」基准文档。配套静态 demo = `F:\workbench\ui\优化阶段2\workbench-整体优化-qiaomu-v8.html`（以下简称 **v8 demo**）。
> **怎么用**：① 直接复制下方「给 PM 的提示词」段落到聊天工具交给 PM；② 还原细节看「UI 还原规格」；③ 验收看末尾「验收清单」。
> **权威顺序**：① v8 demo（像素事实） ＞ ② 本文 ＞ ③ `DESIGN.zh.md`（本文已逐条标出对 DESIGN 的**已确认偏离**，PM 不得"按规范自动修正"这些偏离）。
> **基线**：真实前端已在 `F:\workbench\localhost\static\index.html`（含 T11–T21 入口管理功能）。v8 是在其之上的**视觉/交互打磨**，不是从零开发——PM 应 diff 到现有真实前端，而非重写。

---

## 0. 给 PM 的提示词（可直接复制）

```
【任务】把个人工作台「优化阶段2」的 UI 打磨版（qiaomu-v8）还原进真实前端。

【基准文件】
- 静态还原 demo：F:\workbench\ui\优化阶段2\workbench-整体优化-qiaomu-v8.html（浏览器直接打开即可，数据是前端 mock，无需后端）
- 现真实前端：F:\workbench\localhost\static\index.html（已含入口管理 v8 功能：搜索/编辑/分组/批量删除/分组重命名/拖拽改分组/卡片打开箭头/详情抽屉）
- 设计系统权威：F:\workbench\DESIGN.zh.md
- 交付与验收清单：F:\workbench\docs\优化阶段2-qiaomu-v8-交付与验收清单.md（本文件）

【目标】最大程度 1:1 还原 v8 demo 的视觉与交互；区分「纯视觉/位置/大小」和「功能向」两类改动：
1) 视觉/位置/大小改动（CSS 即可，无后端）：卡片名称/meta 行距、star 与 → 箭头位置与大小、分组去 hairline 线改用「分组标题+留白」分隔、文件夹 Tab 与启动 Tab 的头部重排（启动 Tab 加「快捷启动」大标题、搜索栏与「＋/管理」按钮同行）、hero 区去掉装饰 eyebrow。
2) 功能向改动（需改交互/后端，见文档「功能向改动」段）：F1 拖拽卡片级插入线、F2 启动项详情抽屉（需后端给 app/url 补 note+added 字段）、F3 启动项「查看详情」入口（v8 落地为右键菜单项，非 hover 图标）、卡片主点击一步启动、右键菜单（编辑/删除/详情）替代卡片多按钮、搜索过滤、收藏上限 8/5。

【重要·不要回退的偏离】v8 是用户逐版拍板的，以下与 DESIGN.zh.md 旧值不同但已确认，禁止"按规范自动修回"：
- 卡片网格固定 288px 宽（DESIGN §352 原写 minmax(240px,1fr) 自适应）→ 以 v8 的 288px 为准。
- 文件夹 Tab hero 已删「最近打开/继续上次」eyebrow（DESIGN 原写有）→ 保留删除。
- 分组之间已删 hairline 横线，改「分组标题(15px/600) + 留白」分隔（DESIGN 留白哲学原强调用 hairline）→ 这是用户参考图决策，覆盖该局部。
- 抽屉机制目前是「挤开式」(.main.shifted 收窄主区)，与 DESIGN 覆盖式浮层冲突——此项【待拍板】，先按现状挤开式还原，等用户定。

【还原方法】
- 浏览器打开 v8 demo，对照真实前端逐屏截图比对；用 DevTools 读 computed style 取精确数值（本文也给了数值表）。
- 色值/字号一律走 CSS 变量（DESIGN token），禁止内联 hex；圆角全站 2px（唯一例外抽屉返回胶囊 20px pill）；无 box-shadow、无 gradient、无 rgba 模拟层级；导航选中态是左侧 1px 细竖线 + 文字变白（非背景填充/药丸）。
- 图标 line 风格内联 SVG，stroke 1.5，currentColor。

【交付要求】按本文「验收清单」逐条自查，回复时附「每项 ✅/❌ + 截图」。

【待拍板】抽屉机制（挤开 vs 覆盖）、窄屏断点、启动 Tab 是否补「添加软件/添加书签」虚线卡（mira2_v2 基线有，v8 demo 未带）。
```

---

## 1. 还原基准与文件清单

| 角色 | 路径 | 说明 |
|---|---|---|
| **还原基准（像素事实）** | `F:\workbench\ui\优化阶段2\workbench-整体优化-qiaomu-v8.html` | 浏览器直接打开即可（数据前端 mock）。所有位置/大小以它为准 |
| 真实前端（diff 目标） | `F:\workbench\localhost\static\index.html` | 已含 T11–T21 入口管理功能，v8 在其上打磨 |
| 后端模块 | `F:\workbench\localhost\modules/` | F2 需给 app/url 条目补 `note`+`added` 字段 |
| 设计系统权威 | `F:\workbench\DESIGN.zh.md` | 本文件已标注对它的已确认偏离 |
| 旧版验收清单（勿混淆） | `workbench-入口管理优化-v8_UI还原与验收清单.md` | 那是「入口管理 v8」，与本次「qiaomu-v8 打磨」是两件事 |

**打开方式**：双击 demo 文件即可；如需本地服务器预览，`cd F:\workbench && python -m http.server 7979`（沙箱写盘坑见 STATUS D05，验证用 Read 真读）。

---

## 2. 设计 Token 总表（v8 实际 :root）

> 以下为 v8 demo 的真实变量值，与 DESIGN 一致部分是权威 token；若与 DESIGN 文字描述不同，以本表（=demo）为准。

### 颜色
| 变量 | 深色 | 浅色 | 用途 |
|---|---|---|---|
| `--bg` | `#000000` | `#ffffff` | 主背景（纯黑，非深灰） |
| `--surface` | `#0a0a0a` | `#fafafa` | 抽屉/弹窗/批量条抬升表面 |
| `--text` | `#ffffff` | `#000000` | 主文字/图标 |
| `--muted` | `#666666` | `#999999` | 副标题、卡片 meta、区块标题 |
| `--muted-light` | `#888888` | `#666666` | eyebrow、footer、路径 |
| `--hairline` | `#333333` | `#e0e0e0` | 所有边框/分隔线 |
| `--hairline-hover` | `#555555` | `#cccccc` | hover 边框 |
| `--hairline-soft` | `#222222` | `#e0e0e0` | 待办项底部分隔（比 hairline 更暗） |
| `--primary` | `#4285f4` | `#1967d2` | 唯一强调蓝（星标/聚焦/链接/删除危险 hover 用 #ff5c5c 仅右键删除） |
| `--path` | `#444444` | `#999999` | 路径文字 |
| `--radius` | `2px` | `2px` | 全站圆角（唯一例外：抽屉返回胶囊 20px pill） |

### 字体
- 字栈：`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`（无衬线，中文优先 PingFang/雅黑；不引外部字体/衬线）
- 全局 `font-variant-numeric: tabular-nums`（数字对齐）；`font-size:14px; line-height:1.5` 基准

### 字号/字重速查（v8 用到）
| 位置 | 字号 | 字重 | 行高 | 备注 |
|---|---|---|---|---|
| hero 主标题（"项目资料"/"快捷启动"） | 52px | 500 | 1.1 | letter-spacing -.5px |
| 抽屉标题 | 26px | 500 | 1.2 | |
| 卡片名称（文件夹卡） | 16px | 500 | 1.35 | letter-spacing -.2px；`padding-right:34px`（给 star 留位） |
| 卡片名称（启动卡 .sm） | 15px | 500 | — | |
| 卡片 meta | 13px | 400 | 1.5 | 文件夹=`N 项`；启动=分组名 |
| 分组标题 .g-name | **15px** | **600** | — | letter-spacing -.2px（DESIGN title-sm 原 500，v8 提 600 作锚点） |
| 区块标题 .block-title | 11px | 500 | — | uppercase + letter-spacing 2.5px（eyebrow） |
| 侧栏导航/品牌 | 13–14px | 400 | — | |
| 速记/待办输入框 | 22px | 400 | 1.3 | 仅底边线 |

### 间距/圆角/动效
- 主区 `padding:48px 56px`；侧栏 `240px` `padding:32 24 20`
- 卡片网格 `repeat(auto-fill, 288px)` `gap:16px`（**288px 固定**，非 DESIGN 的 240px 自适应）
- 卡片 `padding:20px`；启动卡 `.sm` `padding:18px 20px`
- 圆角全站 `2px`；抽屉返回胶囊 `20px`
- 过渡：全局 `0.15s ease`，仅 `color/border-color/opacity/transform`；抽屉滑入 `0.2s`；按压 `active` `scale(.97~.992)`；`prefers-reduced-motion` 全关动画
- 无 `box-shadow`、无 `gradient`、无 `rgba()` 模拟层级（拖拽/选中高亮用主蓝描边或 opacity）

---

## 3. UI 还原规格（按区域，精确数值）

### 3.1 骨架 / 侧栏
- `.app` flex 横排，高 `100vh`
- 侧栏 240px，右 1px hairline，内 `padding:32 24 20`
- 品牌「工作台」13px、letter-spacing 1px、muted-light、距导航 48px
- 导航 3 项（文件夹/启动/待办），各 18px line 图标 + 14px 文案 muted，hover→text
- **选中态**：文字变白 + 左侧 1px 竖线（`::before`，`left:-24px` 贴侧栏外缘、`top:50%` 居中、`width:1px`、`height:20px`、色 text）——**非背景填充/非药丸/非左边框加粗**
- 底部 `margin-top:auto`：速记输入（仅底边线 1px hairline、13px、placeholder「速记…按回车存入待办」）+ footer（左「本地 · 零账号」11px muted，右 sun 主题图标 14px）
- 主区 `flex:1; overflow-y:auto; padding:48 56`；抽屉展开时 `.main.shifted{padding-right:476px}`

### 3.2 文件夹 Tab
- `#hero`：`margin-bottom:8px`（与「常用入口」直接衔接，无大留白/分隔线）
  - hero-title 52px/500/1.1（如「项目资料」）
  - hero-meta 13px muted（「N 项 · 最近修改」）
  - hero-path 12px `--path`（如 `F:\...`）
  - ghost-btn「打开 →」：仅 1px hairline 边框、无填充、hover 边框→text
  - **v8 已删** DESIGN 原写的「最近打开」「继续上次」eyebrow
- 区块标题「常用入口」`.block-title` `margin-top:24px`（eyebrow 样式）
- 卡片网格（常用入口，folder 卡，上限 8）
- `#folder-toolbar` `margin-top:24px`：搜索框（flex:1，底边线 1px hairline，14px，placeholder「搜索入口…」）+ 「＋」添加按钮（仅图标，1px hairline，+ 图标 14px primary）+ 「管理」按钮（1px hairline，13px）
- 「全部入口 →」collapse（13px muted，hover primary）
- `#folder-groups`：分组渲染（见 3.4）

### 3.3 启动 Tab
- `.launch-hero` `margin-bottom:24px`：
  - hero-title「快捷启动」52px/500
  - hero-meta「搜索并启动软件 / 打开网址」13px muted
- `#launch-toolbar`：**搜索框 + 「＋」+「管理」同处一行**（与文件夹 Tab 工具栏对称）
  - 搜索框 placeholder「搜索软件/网址…」，回车精确匹配则启动/打开
- 区块标题「常用软件与网址」`margin-top:32px`
- 常用区（app+url 混合一个 grid，上限 5）
- 「全部软件 →」collapse → `#app-groups`；「全部网址 →」collapse（`margin-top:28px`）→ `#url-groups`（均分组渲染）

### 3.4 分组（folder / app / url 通用）
- **v8 已删分组之间的 hairline 横线**（`.group` 无 `border-top`），改用「分组标题 + 留白」分隔
- `.group` `margin-top:40px`（首组 `24px`）
- `.group-head` `padding:0 0 16px`、`gap:10px`、可点击折叠
- `.caret` 14px muted，展开态 `rotate(90deg)`、收起 `rotate(0)`
- `.g-name` **15px/600**、letter-spacing -.2px、text 色（视觉锚点）
- `.g-count` 12px muted
- hover 组头才显「重命名分组」铅笔按钮（15px，opacity 0→1）；选择模式显「全选」
- `.group-body .grid` `margin-top:4px`（标题紧贴卡片）

### 3.5 卡片（entry-card / launch-card 共用）
- `.card`：相对定位、`border:1px hairline`、`radius:2px`、`padding:20px`、flex 列、`min-height:96px`、transition `border-color .15s + transform .08s`、背景透明
- hover：边框→`hairline-hover`；**常用(fav)卡 hover `#555`，非常用 hover `#444`**（禁止背景色变化）
- `.c-name` 16px/500、line-height 1.35、letter-spacing -.2px、`padding-right:34px`、`margin-bottom:6px`（v8 加大行距，更舒展）
- `.c-meta` 13px muted、`min-height:20px`、line-height 1.5（文件夹=`N 项`；启动=分组名）
- `.star`：右上 `top:18 right:18`、24px 容器、muted、收藏变 primary；`::after inset:-4px` 扩到 32px 热区；svg 22px
- `.card-arrow`（→ 箭头）：右下 `right:18 bottom:18`、24px、text 色、`opacity:0`→hover `1`（.15s）；svg 22px `stroke:1.5`；**folder/app/url 统一用 → 箭头**（v8 去掉了 app/url 的 ↗ external 图标）
- `.card.sm`（启动卡）：`padding:18 20`、`c-name 15px`、`c-meta 12px`
- `.card.selected`：边框 primary
- 加载态：`.loading` `opacity:.5` + `pointer-events:none` + 20px 转圈（border 2px hairline，top primary，spin .7s）

### 3.6 右键菜单（替代卡片多按钮）
- `.ctx-menu` fixed、`z:300`、`min-width:160px`、bg `#0a0a0a`、border 1px hairline、radius 2px、`padding:4px`
- 项：13px muted、gap 10px、`padding:8 10`、hover→text + bg hairline；`.danger` hover `#ff5c5c`；图标 15px；分隔 1px hairline
- **folder 卡菜单**：打开文件夹 / （分隔） / 编辑 / 删除
- **app/url 卡菜单**：启动或打开 / 查看详情 / （分隔） / 编辑 / 删除
- 点别处/失焦自动关；定位不超出视口

### 3.7 抽屉
- `.drawer` fixed right 0、`width:420`、`height:100vh`、bg surface、左边 1px hairline、`padding:32 28`、`transform:translateX(100%)→0`（.2s）、`z:100`、flex 列
- 头部：左「← 文件夹」胶囊（pill 20px、1px hairline、12px muted-light、hover text）/ 右 ✕（18px muted，热区 ≥32px）
- 标题 26px/500；副标题 13px muted；hairline 分隔；文件行（图标 15px + 名称 14px + 时间 12px muted 靠右）
- **文件夹模式**：标题=文件夹名、副标题=`N 项·最近修改`；抽屉内文件夹点击就地进子目录（drawerStack 导航历史），文件点击才打开；返回=回上一级或关
- **启动模式（F2）**：标题=入口名、副标题=类型·分组；主体三行：路径(target) / 注释(note) / 添加日期(added)；底部「启动 / 打开网址」按钮
- **机制现状 = 挤开式**（`.main.shifted` 收窄主区 `padding-right:476px`）—— 与 DESIGN 覆盖式浮层冲突，**待拍板**（见 §5）

### 3.8 弹窗 / 批量条 / 待办（保持既有，未改）
- 添加/编辑弹窗：420px、surface 底、1px hairline、radius 2px、padding 28；标题 16px/500；输入框仅底边线；启动 Tab 添加时弹窗内「软件/网址」类型段（active 边框 primary）；确定按钮 bg primary 白字
- 批量条：fixed 底部居中、surface 底、1px hairline、radius 2px、padding 12 20、gap 16、min-width 320；「已选 N 项」+ 全选可见/取消/删除
- 待办：输入 22px 底边线；项 gap 12、padding 14 0、底 1px `#222`；勾选 16px；完成态删除线+变灰；状态行 11px muted

---

## 4. 功能向改动（需改交互/后端，PM 落回真实前端）

> 视觉改动见 §3（CSS 即可）。以下为**功能/行为**改动，含 3 个新功能（F1/F2/F3）与若干交互调整。验收基准 `DESIGN.zh.md` + `mira2_v2_UI交付文档.md`。

| # | 改动 | 类型 | 落回要点 | 验收 |
|---|---|---|---|---|
| **F1** | 拖拽卡片改分组（卡片级插入线） | 新功能 | 保留现有整组放置；改为卡片级 2px 主蓝实线 `.card.drop-before::before` / `.drop-after::after`，按 `offsetY` 判 before/after；保留 `onDropGroup(type,id,group)` 同步 group 字段；补 `curDragId` 屏蔽拖到自身；同类型可拖、跨类型不可 | 拖到目标组卡片上/下半区显主蓝实线，松手改 group 重渲染；无旧蓝虚线框 |
| **F2** | 启动项详情抽屉（路径/注释/添加日期） | 新功能 | 复用 `.drawer`，新增 `drawerMode`('folder'\|'launch')/`drawerItem`；**后端 app/url 条目补 `note`+`added` 字段**（core.add_entry/update_entry 加可写字段、扫描不丢）；抽屉显示三项 + 底部启动按钮 | 点「查看详情」滑出抽屉显三项，按钮可启动；不误弹文件夹抽屉 |
| **F3** | 启动项「查看详情」入口 | 新功能（落地形态变更） | **v8 落地为右键菜单项「查看详情」→ `openLaunchDrawer`**，非早期方案的 hover info 图标。主点击仍一步启动（兼容防抖） | app/url 卡右键有「查看详情」；主点击直接启动带转圈防抖 |
| **INT-1** | 卡片主点击一步启动/打开 | 交互调整 | folder 卡主点击=打开文件夹抽屉；app/url 主点击=`withCardLoading`→`launchApp`/`openUrl`（带转圈+防重复，封顶 3s） | 主点击直接出结果；重复点击被防抖忽略 |
| **INT-2** | 右键菜单替代卡片多按钮 | 交互调整 | 编辑/删除/详情收进右键菜单（规范反模式：不在卡片暴露多按钮）；folder=打开文件夹/编辑/删除；app/url=启动或打开/查看详情/编辑/删除 | 卡片上无编辑/删除/info 按钮；右键可触达全部操作 |
| **INT-3** | 搜索过滤（folder/app/url 实时） | 交互调整 | 文件夹 Tab 搜索框实时过滤分组；启动 Tab 搜索框实时过滤 + 回车精确匹配启动 | 输入即过滤；回车精确命中则启动 |
| **INT-4** | 收藏上限 8/5 | 常量 | folder 常用上限 8；app/url 常用上限 5（CAP 常量，接入后端后对齐存储策略） | 超出上限收藏被拦截提示 |
| **INT-5** | 启动 Tab 头部重排 | 视觉+交互 | 加「快捷启动」大标题；搜索框与「＋/管理」同行（见 §3.3） | 标题在、搜索与按钮同行 |

> 注：F1/F2/F3 在 STATUS.md「待 PM 落回」小节已有记录（T25/T27/T28），本文件为还原版口径，**F3 实现形态以 v8 右键菜单为准**（覆盖早期 hover 图标方案）。

---

## 5. 与 DESIGN.zh.md 的已确认偏离（PM 禁止"按规范自动修回"）

| 偏离点 | DESIGN 原值 | v8 现状 | 决策 |
|---|---|---|---|
| 卡片网格宽度 | `minmax(240px,1fr)` 自适应（§352） | **`repeat(auto-fill,288px)` 固定 288px** | ✅ 用户拍板，以 v8 为准 |
| 文件夹 hero 装饰 | 有「最近打开」「继续上次」eyebrow（§文件夹Tab） | **已删**，仅标题+meta+path+按钮 | ✅ 用户拍板，保留删除 |
| 分组分隔 | 留白哲学强调"区块间用 hairline"（§留白哲学） | **删 hairline，改分组标题(15px/600)+留白** | ✅ 用户参考图决策，覆盖该局部 |
| 分组标题字重 | title-sm 500 | **15px/600** 作视觉锚点 | ✅ 用户拍板，保留 |
| 抽屉机制 | **覆盖式浮层**（fixed 盖主区，§352/§抽屉） | **挤开式**（`.main.shifted` 收窄） | ❓ **待拍板**（先按现状还原） |
| 启动 Tab 添加卡 | mira2_v2 有「添加软件/添加书签」虚线卡 | v8 demo 仅补工具栏「＋」图标按钮 | ❓ 待定（是否补虚线卡） |
| 卡片名称行高 | title-md 1.4 | 1.35（微调更紧凑） | ✅ 可忽略级 |

---

## 6. 验收清单（可勾选，逐条回复 ✅/❌ + 截图）

### 6.1 视觉 / Token 合规
- [ ] 纯黑底 `#000`，无深灰；surface `#0a0a0a`；单一蓝 `#4285f4`
- [ ] 全站圆角 2px；仅抽屉返回胶囊 20px pill；无 8/12/16px 大圆角
- [ ] 无 box-shadow、无 gradient、无 rgba 模拟层级（hover/选中用主蓝描边或 opacity）
- [ ] 导航选中态 = 左侧 1px 细竖线 + 文字变白（非背景/药丸/左边框加粗）
- [ ] 色值/字号走 CSS 变量（DESIGN token），无内联 hex
- [ ] 图标 line 风格内联 SVG，stroke 1.5，currentColor

### 6.2 布局 / 位置 / 大小
- [ ] 卡片网格固定 `288px` 宽、gap 16px（非自适应）
- [ ] 卡片 `padding:20px`；启动卡 `.sm` `18px 20px`；`min-height:96px`
- [ ] 卡片名称 16px/500、`margin-bottom:6px`、`line-height:1.35`、`padding-right:34px`；meta 13px/1.5
- [ ] star 右上 `18px`、24px 容器、svg 22px、hover 热区 32px
- [ ] → 箭头右下 `18px`、24px、svg 22px、stroke 1.5、hover 淡入；folder/app/url 统一 →
- [ ] 分组无 hairline 线；组间 40px 留白（首组 24px）；`.g-name` 15px/600
- [ ] 文件夹 Tab：hero 无 eyebrow、与「常用入口」直接衔接；工具栏（搜索+＋+管理）`margin-top:24px`
- [ ] 启动 Tab：「快捷启动」52px 大标题 + 搜索框与「＋/管理」同行；「常用软件与网址」`margin-top:32px`
- [ ] 主区 `padding:48 56`；侧栏 240px

### 6.3 交互
- [ ] 卡片 hover：边框变亮（常用 #555 / 非常用 #444），无背景色变化
- [ ] 卡片主点击：folder=开抽屉；app/url=一步启动带转圈+防重复
- [ ] 右键菜单：folder=打开文件夹/编辑/删除；app/url=启动或打开/查看详情/编辑/删除；点别处关闭
- [ ] 拖拽 app/url 卡到目标组：显 2px 主蓝插入线，松手改 group 重渲染；跨类型不可拖
- [ ] 分组标题点击可折叠/展开；hover 显重命名；选择模式显全选
- [ ] 搜索实时过滤；启动 Tab 回车精确匹配启动
- [ ] 主题切换（sun）整套 token 翻转正常（深浅都看一遍）

### 6.4 功能（含 F1/F2/F3）
- [ ] **F1** 卡片级拖拽插入线生效，旧整组蓝虚线框消失
- [ ] **F2** 启动项详情抽屉显示 路径/注释/添加日期 三项，后端已补 `note`+`added` 字段；按钮可启动
- [ ] **F3** app/url 卡右键「查看详情」可达（落地形态=右键菜单项）
- [ ] 收藏上限 folder 8 / app·url 5，超限拦截提示
- [ ] 添加/编辑弹窗（启动 Tab 类型段 软件/网址）、批量删除、待办增删改+拖拽排序 均可用

### 6.5 规范合规（无回归）
- [ ] 侧栏底部全局速记输入未被移除/遮挡
- [ ] 抽屉/弹窗/批量条复用既有组件 token，未新发明
- [ ] 无时长 >0.3s 或位移型动画违规；过渡仅 color/border-color/opacity/transform
- [ ] `prefers-reduced-motion` 下动画关闭

---

## 7. 待 PM / 用户拍板
1. **抽屉机制**：挤开式（现状）vs 覆盖式（DESIGN 定稿）——未拍板，先按挤开式还原。
2. **窄屏断点**：v8 仅有 `@media(max-width:900px)` 硬化（侧栏 208px、hero 40px、抽屉 360px、网格 `minmax(200px,1fr)`）；移动/平板正式断点待定。
3. **启动 Tab 添加卡**：是否补 mira2_v2 的「添加软件/添加书签」虚线卡（v8 demo 仅工具栏「＋」）。
4. **v1.0 旧文档**：`F:\workbench\ui\工作台 UI 设计规范 v1.0.md` 已落后于定稿，建议标「已过期，以 DESIGN.zh.md 为准」。

---
*本文件由 UI agent 基于 qiaomu-v8 demo 整理，作为 PM 还原与验收基准；demo 本身不进仓库，本文件进仓库。*
