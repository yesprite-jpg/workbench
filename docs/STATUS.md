# STATUS — 个人工作台 UI 优化阶段

> **动态项目台账**（status-ledger 方法）。本文件是索引快照，覆盖写，永远只有一屏；细节见 [status/](status/) 分片。
> **机制**：把"做到哪了"搬到磁盘，跨会话 / 跨 agent 不依赖对话上下文。
> **配套 Skill**：用户级 `status-ledger`（`~/.workbuddy/skills/status-ledger/SKILL.md`），本文档与其规则一致。

---

## 头部

- **项目名**：个人工作台（Workbench）本地零账号工作台
- **代码位置**：`F:\workbench`
  - 真实前端：`F:\workbench\localhost\static\index.html`（业务逻辑归用户，UI agent 不直接改）
  - 设计原型：`F:\workbench\ui\优化阶段\`（已批准开发基线 + 优化 demo）
  - 设计系统权威：`F:\workbench\DESIGN.zh.md`（项目根）；`F:\workbench\docs\` 下有 MOTION.zh.md / PRD-v1.md
- **当前阶段**：UI 优化阶段 —— 暗色极简定稿 v1，以 `mira2_v2.html` 为批准开发基线
- **最后更新**：2026-08-17 16:57

---

## 当前进度

| 模块 | 状态 | 备注 |
|---|---|---|
| 设计系统定稿 `DESIGN.zh.md` | ✅ 完成 | 暗色极简：纯黑 `#000` + 单蓝 `#4285f4` + 全站 2px 圆角；已逐条对齐 `mira2_v2.html` 实测 CSS |
| `mira2_v2.html` 基线原型 | ✅ 完成（批准开发） | 三层骨架 + 文件夹/启动/待办三 Tab + 默认展开抽屉 + 侧栏常驻速记行 |
| 入口管理优化 demo（搜索/编辑/分组/添加/批量删除/分组重命名/拖拽改分组） | ✅ 完成（v7 拖拽改分组） | `workbench-入口管理优化-demo-v7.html`；v6 基础上新增：非选择模式下卡片可拖拽，整组（组头+组体）为放置目标，拖入即把该卡片 `group` 字段同步改为目标组名（拖到「未分组」清空分组），整块重渲染；仅同类型（folder/app/url）可互拖；放置高亮走 `.group.drop-target` 虚线 primary 描边，不引入新色 |
| 真实前端"入口管理优化"（v8 功能落地） | ✅ 已完成（T11–T14） | 2026-08-15 因 bug 回滚至 `36a0b78`；现按 v8 demo + 验收清单重做：后端编辑/批量删除/重命名 + 前端搜索/行内编辑/分组折叠/选择模式/拖拽/卡片打开箭头/整段折叠；详见 T11–T14 |
| 抽屉文件夹就地导航 | ✅ 已完成（T15 + T16） | T15 前端逻辑落地；T16 补后端 `path` 字段修复点击无法进入子目录；干净服务下已验证可进入 mediaTemp 等子目录 |
| 启动 Tab 添加按钮（软件/书签） | ✅ 完成（v8 仿文件夹 Tab） | demo v8：软件/网址工具栏各补「＋」添加按钮（class `add-btn icon-only`，仅图标，文案靠 title/aria-label），绑定 `openAdd('app')`/`openAdd('url')`，复用编辑弹窗与 `mockAdd`（早已支持 app/url）；`openAdd` 标题随类型变「添加软件/添加网址」 |
| v8 UI 还原与验收清单 | ✅ 完成 | 新建 `workbench-入口管理优化-v8_UI还原与验收清单.md`：v8 相对 mira2_v2 的 delta 指引 + 可勾选验收清单（视觉/布局/功能/交互四维）；含给 PM 引导话术、抽屉机制冲突待拍板项 |
| 优化阶段2 UI agent 打磨（v2/v3/v4/v5/v6/v7/v7c 示范 demo：视觉走查/拖拽插入线/启动Tab合并/单搜索栏+详情抽屉/主点击直开+详情按钮/卡片排版按DESIGN重做/卡片按钮收到底部操作栏/整体UI打磨 qiaomu-v1/qiaomu-v2/qiaomu-v3 按其他agent规范重排/qiaomu-v4 去分隔线与药丸/qiaomu-v5 hero去装饰+卡片行距star箭头微调/qiaomu-v6 folder去线+launch大标题与工具栏同行/qiaomu-v7 folder常用入口与全部入口间去 divider/qiaomu-v8 分组线去除用分组标题+留白做分隔） | ✅ 完成（T24–T39，含 F1/F2/F3 待 PM 落回） | 基于 T22 真实前端快照 demo 迭代，仅出示范 HTML（`ui/优化阶段2/`），不碰 localhost/、不进仓库；§8 抽屉机制仍搁置；台账按用户要求改过的都写 |
| 优化阶段2 qiaomu-v8 PM 交付与验收清单 | ✅ 完成（T40） | 新建 `docs/优化阶段2-qiaomu-v8-交付与验收清单.md`：给 PM 的还原提示词 + 精确规格 + 功能向改动(F1/F2/F3+INT) + 与 DESIGN 已确认偏离表 + 五维验收清单；demo 不进仓库、本文档进仓库 |
| qiaomu-v8 还原进真实前端 | ✅ 完成（T41） | 以 v8 demo 为蓝本整体覆盖 `localhost/static/index.html` 后精准替换数据层：mock→fetch、收藏真持久化、导航图标兼容、F2 后端 note/added（隔离单测 ALL PASS）、弹窗备注字段、hash 路由、移除自动抽屉；视觉 token 代码级逐条对齐验收清单 §3/§5，5 处已确认偏离全保留；node --check + serve.py curl 验证通过，浏览器肉眼复核待用户做 |
| 文件夹点击"失灵"排查 + serve.py 禁缓存 | ✅ 完成（T42） | 用户反馈点文件夹打不开；比对 HEAD 原版前端确认点击逻辑无回归，puppeteer 真实 Chrome 点击验证抽屉正常打开（媒体库 23 文件，无 JS 报错）；根因是 serve.py 无缓存头导致浏览器缓存旧版 index.html；已给 `Handler._send` 加 `Cache-Control: no-store` 等头并重启生效 |
| 抽屉机制定稿 | ❓ 待拍板 | demo 实际为挤开式（`.main.shifted{padding-right:476px}`），规范写覆盖式，二者冲突；本期按现状还原 |
| 按 Tab 导入导出数据 | ✅ 完成（T44） | 回滚到 T43 后重新实现；根因 = 旧 T44 的 folder 识别与 core.py 约定冲突（假设 `type=='folder'`，但真实 folder 无 type），导致导出为空、导入边界错误；新 `backup.py` 统一使用 `type is None or type=='path'`；临时副本 6 项断言全过 |
| 前端右键单条删除 key 前缀 bug 修复 | ✅ 完成（T47） | 根因 = `index.html:676` 把 `selId(type, keyOf(...))` 当成裸 key 发给 `delOne`，导致请求体 key 带 `type::` 前缀，后端 normpath 后永远失配；修复后 curl 删除 folder/app 均返回 `{"ok":true}`；服务已重启 |
| 待办删除按钮 hover 显示 + 每个 Tab 旁 hover 导入导出按钮 | ✅ 完成（T48 + T51） | T48 先改为常驻可见；T51 按用户要求改回 hover 显示（`.t-del` 默认 `opacity:0`，`.todo-item:hover .t-del{opacity:1}`）；导航 `.nav-actions`（导出/导入）保持 hover 显示；复用 T44 `backup.py` 接口；browser-skill + node --check 验证通过 |
| 导出按钮 JS 报错修复（T50） | ✅ 完成 | 根因：全局数组变量 `URL` 遮蔽浏览器原生 `URL` 构造函数，导致 `exportTab` 调用 `URL.createObjectURL` 报 `is not a function`、导出失败；将数组变量重命名为 `URLS`（声明+赋值+渲染 filter×2+list×2+hits 共 7 处引用），原生 API 恢复；browser-skill 实跑 `exportTab('folder')` 确认 `typeof URL.createObjectURL==='function'` 且 alert 未被触发（`err:null`） |
| 待办删除按钮从常驻改回 hover 显示（T51） | ✅ 完成 | 用户反馈 T48 常驻删除按钮观感不佳，要求改回 hover 出现；仅改 CSS：`.t-del` 默认 `opacity:0`，`.todo-item:hover .t-del{opacity:1}`，加 `transition`；JS 无改动；browser-skill 验证默认 opacity 0 + CSS 规则 hover opacity 1 生效；修改前已打 tag `T51-baseline` |
| 待办删除按钮 hover 仍不可见修复（T52） | ✅ 完成 | 根因：`.t-del` 内联 SVG 未设尺寸，导致元素实际宽高 0px，hover 时虽有 `opacity:1` 但完全不可见；修复：给 `.t-del` 加 `width:14px;height:14px;display:inline-flex` 并约束内部 SVG 为 14×14，hover 行时同时 `opacity:1;color:var(--text)`（白色）；browser-skill 验证元素尺寸恢复 14×14；修改前已打 tag `T52-baseline` |

**下一步**：① 拍板抽屉机制（挤开式 vs 覆盖式）；② 启动 Tab 添加按钮已补（v8），文件夹/启动双 Tab 功能已对齐。
**常用命令**：`cd /f/workbench && python -m http.server 797x`（本地预览原型，注意沙箱 FS 坑见 D05）。

---

## 待你确认

- **抽屉机制**：demo 实际是 `.main.shifted{padding-right:476px}` 的**挤开式重排**，而 `DESIGN.zh.md` §7 定稿写的是**覆盖式浮层**（fixed + z-index + transform 滑入盖主区右 420px）。两版冲突，需用户拍板 A(改 demo 为纯覆盖)/B(改规范固化当前混合行为)/折中。→ **未拍板**
- **启动 Tab 添加按钮**：mira2_v2 基线有「添加软件/添加书签」虚线卡，但本次优化 demo 未带（仅补了文件夹「添加入口」）。是否补。→ **待定**
- **v1.0 文档标注**：`F:\workbench\ui\工作台 UI 设计规范 v1.0.md` 已落后于定稿，建议加「已过期，以 DESIGN.zh.md 为准」标注。是否要我加。→ **待定**

---

## 已知缺陷

| ID | 位置 | 描述 | 状态 |
|---|---|---|---|
| D01 | demo 添加入口按钮 | `.add-card` 用 `<button>` 但 CSS 未重置 `background`，深色下呈白/浅灰 | ✅ 已修（v2 加 `background:transparent;font-family:inherit`） |
| D02 | demo 多处硬编码色值 | `.hero-path #444444` / `.card-del:hover #ff6b6b` / `.file-row:hover .f-name #cccccc` / `.modal-err #ff6b6b` 违反单一色相、未走 token | ✅ 已修（v2 全改 `var(--*)`，错误提示改蓝靠文案表达） |
| D03 | demo 分组边界 | 分组间仅靠间距，去盒后易糊 | ✅ 已修（v2 加 `border-top:1px var(--hairline)`） |
| D04 | 真实前端入口管理优化 | 2026-08-15 引入严重 bug，已 `git reset --hard 36a0b78` 回滚；保留添加/删除逻辑 | ⚠️ 已回滚（功能另起 demo 验证） |
| D05 | 沙箱 FS | Bash 后台 server 写盘只落 overlay，真实 `entries.json` 不变；跨 run 视图不一致 | 🔵 已知坑（验证用 Read 工具 / 非沙箱 server，测试后还原） |
| D06 | v4 demo 删除完全失效 | `FOLDER/APP/URL` 用 `const` 声明，但 `delEntry`/`batchDelete` 用 `FOLDER=FOLDER.filter(...)` 重赋值，抛 `TypeError: Assignment to constant variable`，单条与批量删除均失败 | ✅ 已修（v5 改 `let`，node 语法校验通过；待浏览器实跑确认） |

---

## 📋 待 PM 落回真实前端的新功能（feat 示范 · 优化阶段2 demo）

> **职责边界**：本阶段 v2–v6 仅出示范 HTML（`ui/优化阶段2/`），**不碰 `localhost/`、不进仓库**。下方 3 项是从 demo 沉淀出的**新功能（feat）**，需 PM 后续落回真实前端 `localhost/static/index.html` + 后端 `localhost/modules/`。验收基准：`DESIGN.zh.md` + `mira2_v2_UI交付文档.md`。

| # | 新功能 | 示范来源 | 落回真实前端要点 | 验收标准 |
|---|---|---|---|---|
| **F1** | 拖拽卡片改分组（卡片级插入线放置反馈） | v3 `demo-v3.html`（T25） | 真实前端 v8 已有整组 `.drop-target` 蓝虚线框；改为卡片级 2px 主蓝实线插入线 `.card.drop-before::before`/`.drop-after::after`，按 `offsetY` 判 before/after；保留 `onDropGroup(type,id,group)` 同步 group 字段；补 `curDragId` 屏蔽拖到自身 | 拖 app/url 卡到目标组名处显示主蓝实线、松手即改 group 重渲染；无蓝虚线框；同类型可拖、跨类型不可 |
| **F2** | 启动项详情抽屉（路径 / 注释 / 添加日期） | v5 `demo-v5.html`（T27） | 复用现有 `.drawer` 结构，新增 `drawerMode`（'folder'\|'launch'）/`drawerItem`；后端 `entries.json` 的 app/url 条目补 `note`+`added` 字段（core.add_entry/update_entry 加可写字段、扫描不丢）；抽屉标题=入口名、副标题=类型·分组、主体三行（路径/注释/添加日期）、底部「启动/打开网址」按钮 | 点启动项「详情」滑出抽屉显示三项信息，按钮可启动；不误弹文件夹抽屉 |
| **F3** | 启动项「详情」图标按钮（主点击仍一步启动） | v6 `demo-v6.html`（T28） | 仅 app/url 卡 hover 显示 `card-info`（info line SVG，右下 `right:38px`）；绑定 `openLaunchDrawer`（来自 F2）；主点击保持 `withCardLoading` 一步 `launchApp`/`openUrl`（兼容 T19 防抖）；文件夹卡行为不变 | hover 出 info 图标、点它出详情抽屉；主点击直接启动带转圈防抖；两种入口都能启动 |

关联分片：T25 / T27 / T28。本小节是给 PM 的**实现待办**，UI agent 不落地。

---

## Task 索引

| ID | 名称 | commit | 结果 | 分片 |
|---|---|---|---|---|
| T00 | 入口管理优化 demo 新建（搜索/编辑/分组） | 无（原型迭代） | ✅ 完成 | [T00-入口管理优化demo新建](status/T00-入口管理优化demo新建.md) |
| T01 | 产物归档到 优化阶段/ | 无 | ✅ 完成 | [T01-产物归档优化阶段](status/T01-产物归档优化阶段.md) |
| T02 | demo 补「添加入口」按钮（文件夹 Tab） | 无（原型迭代） | ✅ 完成 | [T02-demo补添加入口按钮](status/T02-demo补添加入口按钮.md) |
| T03 | demo 视觉走查 + v2 修正（对照 DESIGN.zh.md） | 无（原型迭代） | ✅ 完成 | [T03-demo视觉走查v2修正](status/T03-demo视觉走查v2修正.md) |
| T04 | 添加入口并入搜索工具栏（同行动态） | 无（原型迭代） | ✅ 完成 | [T04-添加入口并入搜索工具栏](status/T04-添加入口并入搜索工具栏.md) |
| T05 | 批量删除与选择模式 | 无（原型迭代） | ✅ 完成 | [T05-批量删除与选择模式](status/T05-批量删除与选择模式.md) |
| T06 | v5：修复删除 bug + 去勾选框 | 无（原型迭代） | ✅ 完成 | [T06-v5修复删除bug与去勾选框](status/T06-v5修复删除bug与去勾选框.md) |
| T07 | v6：分组重命名（同步入口 group 字段） | 无（原型迭代） | ✅ 完成 | [T07-v6分组重命名](status/T07-v6分组重命名.md) |
| T08 | v7：拖拽卡片改分组（同步 group 字段） | 无（原型迭代） | ✅ 完成 | [T08-v7拖拽卡片改分组](status/T08-v7拖拽卡片改分组.md) |
| T09 | v8：文件夹 Tab 改动复用至启动 Tab（补「＋」添加按钮） | 无（原型迭代） | ✅ 完成 | [T09-v8启动Tab复用文件夹改动](status/T09-v8启动Tab复用文件夹改动.md) |
| T10 | v8：UI 还原交付与验收清单（给 PM） | 无（原型迭代） | ✅ 完成 | [T10-v8还原指引与验收清单](status/T10-v8还原指引与验收清单.md) |
| T11 | 真实代码开发启动（后端编辑/批量删除/重命名 + 前端 v8 全功能） | 02506c8 | ✅ 完成 | [T11-真实代码开发启动](status/T11-真实代码开发启动.md) |
| T12 | 卡片打开箭头（folder 资源管理器打开） | c04067c / 7c6371b | ✅ 完成 | [T12-卡片打开箭头](status/T12-卡片打开箭头.md) |
| T13 | 补回整段折叠按钮（v8 基准） | a8354db | ✅ 完成 | [T13-补回整段折叠按钮](status/T13-补回整段折叠按钮.md) |
| T14 | 移除冗余标题对齐 v8 demo | e4d75be | ✅ 完成 | [T14-移除冗余标题对齐demo](status/T14-移除冗余标题对齐demo.md) |
| T15 | 抽屉内文件夹点击就地进入子目录 | 928c8bc | ✅ 完成 | [T15-抽屉文件夹就地导航](status/T15-抽屉文件夹就地导航.md) |
| T16 | 抽屉子项补 path 字段修复进入子目录失败 | ca78249 | ✅ 完成 | [T16-抽屉子项path字段修复](status/T16-抽屉子项path字段修复.md) |
| T17 | 修复所有 tab 添加入口报 WinError 5 | 无（运行环境修复） | ✅ 已处理 | [T17-修复添加入口WinError5](status/T17-修复添加入口WinError5.md) |
| T18 | 启动 tab 添加软件入口因路径带引号失败 | ef7ccfa | ✅ 已修 | [T18-启动tab路径带引号无法添加](status/T18-启动tab路径带引号无法添加.md) |
| T19 | 卡片点击命令下发即时加载反馈 + 防重复点击 | 6fc5ad5 | ✅ 已修 | [T19-卡片点击加载态反馈防重复](status/T19-卡片点击加载态反馈防重复.md) |
| T20 | 卡片 loading "执行中…" 文字与标题重叠 | e243019 | ✅ 已修 | [T20-加载提示文字与卡片标题重叠](status/T20-加载提示文字与卡片标题重叠.md) |
| T21 | 移除卡片 loading 文案，仅保留转圈动画 | ffc381f | ✅ 已修 | [T21-移除加载文案仅留转圈](status/T21-移除加载文案仅留转圈.md) |
| T22 | 新建优化阶段2 前端快照 demo + UI agent 迭代指引 | 无（UI 交付物不进仓库） | ✅ 完成 | [T22-新建优化阶段2快照demo与UIagent指引](status/T22-新建优化阶段2快照demo与UIagent指引.md) |
| T23 | 修复 demo 打开近乎空白（mock /api/manifest 返回结构错误） | 无（UI 交付物不进仓库） | ✅ 已修 | [T23-demo渲染空白manifest返回结构错误](status/T23-demo渲染空白manifest返回结构错误.md) |
| T24 | 优化阶段2 demo 视觉走查（v2） | 无（原型迭代） | ✅ 完成 | [T24-优化阶段2demo视觉走查v2](status/T24-优化阶段2demo视觉走查v2.md) |
| T25 | 优化阶段2 demo 拖拽修复 + 方案A 插入线（v3，含新功能 F1） | 无（原型迭代） | ✅ 完成（feat·待 PM 实现） | [T25-优化阶段2demo拖拽修复与插入线v3](status/T25-优化阶段2demo拖拽修复与插入线v3.md) |
| T26 | 优化阶段2 demo 启动 Tab 合并（v4） | 无（原型迭代） | ✅ 完成 | [T26-优化阶段2demo启动Tab合并v4](status/T26-优化阶段2demo启动Tab合并v4.md) |
| T27 | 优化阶段2 demo 启动 Tab 单搜索栏 + 启动项详情抽屉（v5，含新功能 F2） | 无（原型迭代） | ✅ 完成（feat·待 PM 实现） | [T27-优化阶段2demo启动Tab单搜索栏与详情抽屉v5](status/T27-优化阶段2demo启动Tab单搜索栏与详情抽屉v5.md) |
| T28 | 优化阶段2 demo 启动项主点击直接打开 + 详情按钮（v6，含新功能 F3） | 无（原型迭代） | ✅ 完成（feat·待 PM 实现） | [T28-优化阶段2demo启动项主点击直接打开与详情按钮v6](status/T28-优化阶段2demo启动项主点击直接打开与详情按钮v6.md) |
| T29 | 优化阶段2 demo 启动 Tab 卡片排版初版（v7，方向错误已修订） | 无（原型迭代） | ✅ 完成（已修订 T30） | [T29-优化阶段2demo启动Tab卡片排版优化v7](status/T29-优化阶段2demo启动Tab卡片排版优化v7.md) |
| T30 | 优化阶段2 demo 卡片排版按 DESIGN 规范重做（v7 修订：star 24px/按钮 32px 热区/hot 用 surface 层级） | 无（原型迭代） | ✅ 完成 | [T30-优化阶段2demo卡片排版按DESIGN规范重做v7修订](status/T30-优化阶段2demo卡片排版按DESIGN规范重做v7修订.md) |
| T31 | 优化阶段2 demo 卡片按钮收到底部操作栏（v7c：解决 star 与 edit/info 重叠） | 无（原型迭代） | ✅ 完成 | [T31-优化阶段2demo卡片按钮收到底部操作栏v7c](status/T31-优化阶段2demo卡片按钮收到底部操作栏v7c.md) |
| T32 | 优化阶段2 整体 UI 打磨（qiaomu-design 工艺吸收：层级/空状态/按压反馈/聚焦主蓝/tabular-nums/reduced-motion/窄屏硬化/去 rgba 拖拽高亮） | 无（原型迭代） | ✅ 完成 | [T32-优化阶段2整体UI打磨qiaomu-v1](status/T32-优化阶段2整体UI打磨qiaomu-v1.md) |
| T33 | 优化阶段2 卡片底部操作栏按参考图重排（qiaomu-v2：hairline 分隔线/药丸类型标签/右下三图标/收紧 padding） | 无（原型迭代） | ✅ 完成 | [T33-优化阶段2卡片底部操作栏按参考图重排qiaomu-v2](status/T33-优化阶段2卡片底部操作栏按参考图重排qiaomu-v2.md) |
| T34 | 优化阶段2 卡片按其他 agent 规范重排（qiaomu-v3：288px 固定宽/单打开箭头/编辑删除转右键菜单/去背景色变化/hover 边框分层） | 无（原型迭代） | ✅ 完成 | [T34-优化阶段2卡片按其他agent规范重排qiaomu-v3](status/T34-优化阶段2卡片按其他agent规范重排qiaomu-v3.md) |
| T35 | 优化阶段2 卡片按参考图去掉分隔线与药丸（qiaomu-v4：统一 → 箭头/去 card-actions/去 ca-type） | 无（原型迭代） | ✅ 完成 | [T35-优化阶段2卡片按参考图去掉分隔线与药丸qiaomu-v4](status/T35-优化阶段2卡片按参考图去掉分隔线与药丸qiaomu-v4.md) |
| T36 | 优化阶段2 hero 去装饰 + 卡片行距/star/arrow 微调（qiaomu-v5） | 无（原型迭代） | ✅ 完成 | [T36-优化阶段2hero去装饰与卡片行距star箭头微调qiaomu-v5](status/T36-优化阶段2hero去装饰与卡片行距star箭头微调qiaomu-v5.md) |
| T37 | 优化阶段2 folder tab 去分隔线 + launch tab "快捷启动"大标题与搜索/按钮工具栏同行（qiaomu-v6） | 无（原型迭代） | ✅ 完成 | [T37-优化阶段2folder去线与launch标题工具栏同行qiaomu-v6](status/T37-优化阶段2folder去线与launch标题工具栏同行qiaomu-v6.md) |
| T38 | 优化阶段2 folder tab 常用入口与全部入口间去 divider（qiaomu-v7） | 无（原型迭代） | ✅ 完成 | [T38-优化阶段2folder常用入口与全部入口间去dividerqiaomu-v7](status/T38-优化阶段2folder常用入口与全部入口间去dividerqiaomu-v7.md) |
| T39 | 优化阶段2 分组线去除，用分组标题 + 留白做分隔（qiaomu-v8：删 .group border-top / 分组间 40px 留白 / 标题 15px·600 锚点） | 无（原型迭代） | ✅ 完成 | [T39-优化阶段2分组线去除用分组标题做分隔qiaomu-v8](status/T39-优化阶段2分组线去除用分组标题做分隔qiaomu-v8.md) |
| T40 | 优化阶段2 qiaomu-v8 PM 交付与验收清单（提示词+规格+功能向改动+DESIGN 偏离+验收清单） | 无（文档交付物） | ✅ 完成 | [T40-优化阶段2qiaomu-v8-PM交付与验收清单文档](status/T40-优化阶段2qiaomu-v8-PM交付与验收清单文档.md) |
| T44 | 按 Tab 导入导出数据（回滚到 T43 后重新实现；修复旧 T44 folder 类型识别冲突） | 76fc49e | ✅ 完成（临时副本 6 项断言全过） | [T44-按Tab导入导出数据](status/T44-按Tab导入导出数据.md) |
| T47 | 前端右键单条删除 key 前缀 bug 修复（`selId` 误传导致 key 带 `type::` 前缀） | 84682be | ✅ 完成（curl folder/app 删除均 ok） | [T47-前端删除key前缀bug修复](status/T47-前端删除key前缀bug修复.md) |
| T48 | 待办删除按钮常驻 + 每个 Tab 旁 hover 导入导出按钮 | d302e1b | ✅ 完成（curl 导出/导入正常；node --check + py_compile 通过） | [T48-待办删除按钮与Tab导入导出按钮](status/T48-待办删除按钮与Tab导入导出按钮.md) |
| T49 | T48 之后回归测试（browser-skill 真机 + curl，确认旧功能未崩） | 无（验证） | ✅ 完成（Tab切换/添加删除 folder·app·url/待办删除/导出导入 全过；运行数据还原） | — |

---

## 流程约定（铁律，接手 agent 只读本文件也须懂）

- **开工前**：先读本文件「当前进度 / 下一步 / 待你确认 / 已知缺陷」四段。不读就开工 = 机制失效。
- **收工时**：写分片 **并且** 更新本索引 —— 一个不可分割的动作。只写一半 = 索引开始骗人。
- **粒度**：一个 task = 一次 git commit = 一个分片。纯验证/原型迭代 task 不 commit 但要写分片，commit 列标「无（原型迭代）」。
- **声称须有当场证据**：写进本文件的「已修/通过」必须是本轮实跑；静态检查（node 语法校验）要说清是哪种，别让人听成"测过了"。
- **待确认项不私自删**；已处理的用删除线标去向。
- **缺陷修好标「已修」留表**，不删。
- **保留版本对比**：用户要求"改动不要覆盖之前的版本，复制出来再改"。原型新版本一律以 `-vN` 或新文件名另存，原版留在 `ui/优化阶段/` 供对比。
