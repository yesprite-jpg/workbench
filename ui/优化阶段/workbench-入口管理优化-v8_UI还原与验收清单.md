# 个人工作台 · v8「入口管理优化」UI 还原交付与验收清单

> 本文是 `mira2_v2_UI交付文档.md`（基线定稿）的**增量还原指引**，专门覆盖 v8 相对基线在「功能项位置 / 大小 / 交互」上的大量调整。
> 原型像素基准：`F:\workbench\ui\优化阶段\workbench-入口管理优化-demo-v8.html`（请勿覆盖，做 A/B 对照用）。
> 设计系统权威：`F:\workbench\DESIGN.zh.md`。
> 基线骨架 / token / 侧边栏 / 三 Tab 骨架请先读基线交付文档 §0–§4；本文件只讲 **delta + 验收**，避免重复。

---

## 0. 给 PM 的引导话术（可直接粘贴转发）

> PM 好，附上工作台「入口管理优化」**v8 最终版**的还原基准与验收清单。
> 这一版相对早期 `mira2_v2` 定稿，改了大量功能项的位置和大小（尤其"添加入口"从折叠体末尾整行卡，挪到了工具栏与搜索框同行、且精简成纯图标；并新增了选择模式/批量删除、分组重命名、拖拽改分组、启动 Tab 对称工具栏）。
> 请按以下方式验收：
> 1. **以 `workbench-入口管理优化-demo-v8.html` 为像素基准**（不要按旧基线 mira2_v2 的布局去做）。
> 2. **深色优先**，浅色为可切换副形态。
> 3. **风格铁律**：纯线条图标、hairline 分隔、2px 近乎直角圆角、单蓝强调、**无阴影无渐变无拟物**。
> 4. 改了什么看本文 §1 变更总览；逐项打勾看 §6 验收清单。
> 5. 有一个抽屉机制冲突（§8）需你拍板，先别按自己的理解做。

---

## 1. v8 相对基线的变更总览（delta）

| # | 模块 | 基线 mira2_v2 | v8 做法 | 性质 |
|---|---|---|---|---|
| 1 | 添加入口 | 折叠体末尾整行虚线卡「＋ 添加入口」(alert 占位) | 工具栏与搜索框**同行右侧**的纯「＋」图标按钮（无文案，title 兜底） | 位置 + 形态变更 |
| 2 | 批量删除 / 选择模式 | 无 | 工具栏「管理」按钮进入选择模式，底部浮层批量条，一次确认删除 | 新增 |
| 3 | 卡片行内编辑 / 删除 | 仅星标 | + hover 编辑铅笔 + hover 删除 × | 新增 |
| 4 | 分组重命名 | 分组名静态不可改 | 非选择模式 hover 铅笔改名，保存后同步该类型所有入口 `group` | 新增 |
| 5 | 拖拽改分组 | 无 | 卡片可拖入其他组，松手改 `group` 并整块重渲染 | 新增 |
| 6 | 启动 Tab 添加 | 基线有「＋ 添加软件 / 添加书签」虚线卡 | v8 工具栏纯「＋」图标（与文件夹对称） | 位置 + 形态变更 |
| 7 | 文字密度 | 按钮带文案 | 添加类按钮自 v4 起**去文案、仅图标**（减少文字密度，符合暗色极简现状） | 风格 |

> 一句话：基线的"添加卡在折叠体里"这一位置已被推翻；"管理 / 选择 / 批量"是全新能力；三个 Tab 的工具栏现在完全对称（搜索 + ＋ + 管理）。

---

## 2. 设计 Token（与基线一致，复述 + 补 `--hairline-soft`）

### 深色（主 · 第一版交付标准）
| Token | 值 | 用途 |
|---|---|---|
| `--bg` | `#000000` | 页面/主区背景（**纯黑**，非深灰） |
| `--surface` | `#0a0a0a` | 抽屉 / 弹窗 / 批量条背景（比主区略亮一档） |
| `--text` | `#ffffff` | 主文字 |
| `--muted` | `#666666` | 次要文字、区块标题 |
| `--muted-light` | `#888888` | eyebrow、footer 文字 |
| `--hairline` | `#333333` | 所有分隔线、边框 |
| `--hairline-hover` | `#555555` | hover 时边框色 |
| `--hairline-soft` | `#222222` | 待办清单项底边线（比 hairline 更暗一档，仅待办区用） |
| `--primary` | `#4285f4` | 蓝色强调（星标选中、聚焦、＋ 图标、管理 active、选择边框、拖拽高亮、保存按钮） |
| `--radius` | `2px` | 全局圆角（近乎直角） |

### 浅色（副形态，可切换）
`--bg:#ffffff` · `--surface:#fafafa` · `--text:#000000` · `--muted:#999999` · `--muted-light:#666666` · `--hairline:#e0e0e0` · `--hairline-hover:#cccccc` · `--hairline-soft:#e0e0e0` · `--primary:#1967d2`

### 通用
- 字体栈：`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`（中文优先 PingFang/雅黑）。
- 图标：line 风格**内联 SVG**（v8 原型已用内联 SVG 字符串，开发对齐此约定，不要引 3 个 CDN）。
- 滚动条：宽 `4px`，thumb = `--hairline`，圆角 `2px`。

---

## 3. 工具栏布局（v8 核心变化）

### 3.1 结构
每个 Tab 的「全部入口 / 全部软件 / 全部网址」区上方固定一个 `.entry-toolbar`（**常驻，不随折叠收起**）：
- `display:flex; align-items:center; gap:12px; margin:8px 0 4px`
- 左：**搜索框** `flex:1; min-width:0`（仅底边线 hairline，14px，focus 边框→text）
- 中：**添加**按钮 `.add-btn.icon-only`（纯 ＋ 图标）
- 右：**管理**按钮 `.manage-btn`（文案「管理」）

三个工具栏完全对称：
| Tab | 搜索 | 添加 ＋ | 管理 |
|---|---|---|---|
| 文件夹 | `#entrySearch` | `#folder-add`（title 添加入口） | `#folder-manage` |
| 软件 | `#appSearch` | `#app-add`（title 添加软件） | `#app-manage` |
| 网址 | `#urlSearch` | `#url-add`（title 添加网址） | `#url-manage` |

### 3.2 添加按钮（纯图标）
- DOM：`<button class="add-btn icon-only" id="folder-add" title="添加入口" aria-label="添加入口"></button>`，内含 ＋ 图标。
- 样式：`border:1px solid var(--hairline); background:transparent; color:var(--muted); padding:8px 10px; border-radius:2px`；＋ 图标 `14px`、`color:var(--primary)`（全站唯一彩色）；`hover` → `border-color:var(--text); color:var(--text)`。
- **文案规则**：按钮本体不显示文字，仅 `title`/`aria-label` 兜底无障碍（符合"减少文字密度"）。

### 3.3 管理按钮
- 文案「管理」，`13px`，`padding:8px 16px`，hairline 描边，`hover`→text。
- 进入选择模式时 `.manage-btn.active{border-color:var(--primary); color:var(--primary)}`。

---

## 4. 卡片交互层（hover 图标 + 选择态）

### 4.1 角标位置（绝对定位，基于卡片 padding：文件夹 20px / 软件网址 16px 20px）
| 角标 | 位置 | 尺寸 | 显隐 |
|---|---|---|---|
| 星标 `.star` | top:14px right:14px | 14px | 常驻；on→primary |
| 编辑铅笔 `.card-edit` | top:13px right:38px（星标左侧） | 15px | **仅 hover 卡片** opacity:1；hover→primary |
| 删除 × `.card-del` | right:14px bottom:14px（软件网址 bottom:12px） | 14px | **仅 hover 卡片** opacity:1；hover→text |

三者均 `stopPropagation`，不与卡片点击 / 选择冲突。

### 4.2 选择态（v5 起已去掉勾选框）
- 仅 `.card.selected{border-color:var(--primary)}`；**无勾选框、无背景变化**。
- 选择模式点卡片主体切换选中；星标 / 编辑 / 删除图标独立事件不误触。

### 4.3 卡片尺寸（与基线一致，复述防走样）
- 文件夹卡：`padding:20px`；名称 `16px weight 500`；meta `13px muted`。
- 软件 / 网址卡：`padding:16px 20px`（更紧凑）；名称 `15px`；desc `12px muted`。
- 网格：`repeat(auto-fill, minmax(240px,1fr))` `gap:16px`。

---

## 5. 分组 / 重命名 / 拖拽

### 5.1 分组折叠
- `.group`：`margin-top:6px; padding-top:16px; border-top:1px solid var(--hairline)`（首组无上边框）。
- `.group-head`：`display:flex; gap:10px; padding:12px 0; cursor:pointer`；caret `14px`（collapsed 旋转 -90°）；名称 `14px weight 500`；数量 `12px muted`。
- 选择模式：组头右侧显「全选」（margin-left:auto）；非选择模式：hover 显「铅笔」编辑（margin-left:auto）。

### 5.2 分组重命名
- 非选择模式 hover 组头 → 右侧出铅笔；点击打开「编辑分组」弹窗（单输入「分组名称」，留空 = 未分组）。
- 保存后该类型所有该分组入口 `group` 同步改名，整块重渲染（卡片 meta 自动变）。

### 5.3 拖拽改分组
- 非选择模式卡片 `draggable="true"`，`cursor:grab`；拖拽中 `.dragging{opacity:.4}`。
- 每组（组头 + 组体）为放置目标：`dragover` 高亮 `.group.drop-target{outline:1px dashed var(--primary); outline-offset:-4px; border-radius:2px}`，组名转 primary。
- 松手：仅**同类型**互拖；目标组「未分组」→ 清空 `group`，否则改目标组名；整块重渲染（计数同步）。

---

## 6. 批量操作（选择模式 + 批量条）

- 进入：工具栏「管理」→ 选择模式（卡片蓝边可选，组头显「全选」）。
- 底部批量条 `.batch-bar`：`position:fixed; left:50%; bottom:24px; transform:translateX(-50%)`；`background:var(--surface); border:1px solid var(--hairline); border-radius:2px; padding:12px 20px; gap:16px; z-index:150; min-width:320px`。
- 内容：「已选 N 项」(`#batch-count`) + 「全选可见」(`ghost-btn`) + 「取消」(`ghost-btn`) + 「删除」(`modal-ok` 实心蓝)。
- 删除交互：仅**一次** `confirm('确定删除选中的 N 个入口？')`，确认后批量 filter、单次重渲染。
- 危险操作**不靠红色**（单一色相约束），靠一次确认兜底；删除按钮用 `modal-ok` 实心蓝。

---

## 7. 弹窗规格

### 7.1 编辑 / 添加入口弹窗 `#edit-modal`
- `.modal` 遮罩 `rgba(0,0,0,.6)` `z-index:200`；`.modal-box` `width:420px; max-width:90vw`，surface 背景 + hairline 边框 + radius 2px + padding 28px。
- 字段：名称 / 路径或地址（标签随类型：folder=路径, app/url=地址）/ 分组（可选）；错误提示 `modal-err` 用 primary（非红）。
- 按钮：取消(ghost) + 保存(`modal-ok` 实心蓝)。Esc / 点遮罩关闭。
- 标题随类型：添加入口 / 添加软件 / 添加网址；编辑时「编辑入口」。

### 7.2 编辑分组弹窗 `#group-edit-modal`
- 同 modal 规格；单字段「分组名称」（留空 = 未分组）。

---

## 8. ⚠️ 抽屉机制冲突（需 PM / 开发拍板，勿自作主张）

- 设计定稿 `DESIGN.zh.md` §7：**覆盖式浮层**（抽屉 fixed 盖在主区右 420px，主区不变）。
- v8 demo 实际：`.drawer{position:fixed; right:0; width:420px; transform:translateX(100%)→open translateX(0)}`（覆盖式），**但** `.main.shifted{padding-right:476px}` 同时存在（点击卡片开抽屉时给 main 加 shifted，把主内容挤开 476px 让位）——结果是"挤开式不遮挡"的**混合态**，与定稿冲突。
- 请二选一并在还原时统一：
  - **A（推荐，对齐规范）**：纯覆盖式——删除 `.main.shifted`，抽屉浮层盖内容，主区 padding 不变。
  - **B**：纯挤开式——抽屉改为 flex 兄弟推走主区（需重设计 z-index，不推荐）。
  - **C**：保持 demo 混合态（需 PM 明确接受"抽屉下方主区留白"的视觉）。
- 无论选哪个，**"卡片点击打开实体文件夹"** 需求本期已搁置，暂按"点卡片开抽屉"还原。

---

## 9. 验收清单（逐项打勾）

### 9.1 视觉 Token
- [ ] 纯黑 `#000` 主区 / `#0a0a0a` 抽屉 surface
- [ ] 单蓝 `#4285f4`（仅用于：＋ 图标、星标选中、管理 active、选择边框、拖拽高亮、保存按钮）
- [ ] 全站 2px 圆角；无阴影、无渐变、无拟物
- [ ] 字体栈中文优先 PingFang / 雅黑
- [ ] 图标 line 内联 SVG（非 CDN）

### 9.2 布局与位置
- [ ] 三个工具栏（文件夹 / 软件 / 网址）均为：搜索 flex:1 + 纯 ＋ 添加 + 管理，**同行、常驻、不随折叠收起**
- [ ] 添加按钮为纯 ＋ 图标（无文字），仅 title 兜底
- [ ] 卡片角标位置正确：星标右上 / 编辑右 38px / 删除右下；编辑、删除仅 hover 显示
- [ ] 分组头 caret + 名称 + 数量；分组间 1px hairline 分隔
- [ ] 批量条为 fixed 底部居中浮层（非内联）

### 9.3 功能
- [ ] 添加：点 ＋ 弹编辑弹窗，标题随类型（添加入口 / 软件 / 网址），保存后落对应分组并整块重渲染
- [ ] 编辑：卡片 hover 铅笔 → 预填弹窗 → 保存改对应字段并重渲染
- [ ] 删除：卡片 hover × → 一次 confirm → 从列表移除
- [ ] 批量删除：管理 → 选 N → 底部条「已选 N 项」→ 删除仅一次 confirm → 批量移除
- [ ] 分组重命名：非选择模式 hover 组头铅笔 → 改组名 → 该类型所有该分组卡片 meta 同步
- [ ] 拖拽改分组：拖卡片到目标组 → 卡片 `group` 改 + 计数同步
- [ ] 收藏上限：文件夹 8 / 软件 5 / 网址 5

### 9.4 交互细节
- [ ] 选择态仅蓝边，**无勾选框**
- [ ] 管理 active 态蓝色描边 / 文字
- [ ] 拖拽放置高亮为虚线 primary，非新色
- [ ] 危险操作无红色，靠一次确认兜底
- [ ] Esc / 点遮罩关弹窗
- [ ] 抽屉机制按 §8 选定方案统一（不混合）

---

## 10. 数据契约对齐（开发接后端）

- 类型：`FOLDER` / `APP` / `URL`，各含 `group` / `fav`；空 `group` → 显示「未分组」。
- 添加：`POST /api/<type>/create`
- 编辑：`POST /api/<type>/update` `{oldKey, name, key, group}`
- 删除：`POST /api/<type>/delete`（建议支持 `{keys:[...]}` 批量）
- 分组重命名：前端遍历同类型 `group` 字段同步（或后端 `POST /api/<type>/rename-group`）
- 拖拽：前端改卡片 `group` 后等同"编辑"提交
- DOM 命名对齐真实 `localhost/static/index.html`：`.card` / `.card-del` / `.card-edit` / `.star` / `.group` / `.group-head` / `.group-body` / `.modal` / `.collapse` / `#entrySearch`
