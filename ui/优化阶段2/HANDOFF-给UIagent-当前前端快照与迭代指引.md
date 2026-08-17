# HANDOFF — 给 UI Agent：当前前端快照与迭代指引（优化阶段2）

> **用途**：你是负责「个人工作台」UI 的 agent。PM 已把当前**真实前端**的完整运行状态提炼成一个**可独立打开、纯前端 mock 的 demo**，放在 `优化阶段2/`。你的职责很窄：**只在 demo 基础上出一份「前端示范 HTML」给 PM 参考，绝不接触项目任何代码**。本文件说明：真实代码在哪（仅参考）、demo 是什么、设计系统、已实现功能、以及迭代时的铁律。
>
> **一句话**：你只改/出示范 HTML（基于 `优化阶段2/workbench-当前UI快照-demo.html` 另存新文件），**不碰 `F:\workbench\localhost\` 任何文件**；用 demo 在浏览器里走查样式/交互；最终把改动落回真实前端 `localhost/static/index.html` 并同步台账，是 **PM 的工作**，不是你的。

---

## 0. 文件地图

| 角色 | 路径 | 说明 |
|---|---|---|
| **真实前端（PM 改，你**不碰**）** | `F:\workbench\localhost\static\index.html` | 业务逻辑 + UI 全在一起；内嵌 JS（无构建步骤）。**你（UI agent）严禁读写它**，它只是功能真源参考。你出的示范 HTML 经 PM 评估后，由 **PM** 把等价改动落回这里。 |
| 真实后端（仅参考，勿改） | `F:\workbench\localhost\serve.py`、`F:\workbench\localhost\modules\core.py`、`app_launch.py`、`url_entry.py`、`folder_entry.py` | 提供 `/api/*`；卡片点击的"慢"发生在 `subprocess.Popen` 之后，前端已用 loading 防抖覆盖。 |
| **本次交付 demo（浏览器看）** | `F:\workbench\ui\优化阶段2\workbench-当前UI快照-demo.html` | 把 `index.html` 的所有 `/api/*` 换成前端 mock 数据，**双击即可在浏览器打开**，点卡片有转圈、抽屉可进子目录、搜索/分组折叠/选择模式都能玩。⚠️ 该 demo 经 **T23（2026-08-16）修复** manifest 返回结构 bug 后已可正常渲染，打开即见完整 UI，无需后端。 |
| 设计系统权威 | `F:\workbench\DESIGN.zh.md`、`F:\workbench\docs\MOTION.zh.md`、`F:\workbench\docs\PRD-v1.md` | 暗色极简定稿 v1，逐条对齐 `mira2_v2.html`。 |
| 旧版 UI 交付物（对比用） | `F:\workbench\ui\优化阶段\`（v1–v8 demo + HANDOFF） | 历史迭代留档，**不要覆盖/删除**；新迭代一律另存新文件。 |
| 项目台账（状态真相源） | `F:\workbench\docs\STATUS.md` + `F:\workbench\docs\status\T*.md` | 每个 task 一 commit 一分片；接手前先读 STATUS.md 的「当前进度 / 下一步 / 待你确认 / 已知缺陷」。 |
| 变更日志 | `F:\workbench\changelog\2026-08-16.md` | 每天一份，按 commit 记录改动。 |

---

## 1. 视觉规范（铁律，改 UI 必须守住）

来源：`F:\workbench\.workbuddy\memory` 的 UI 风格约定（v1 已定稿，mira2_v2 暗色稿锁定）。

- **底色**：纯黑 `#000000`（主）、表面 `#0a0a0a`；浅色仅作可切换副主题（底 `#ffffff`/表面 `#fafafa`）。
- **文字**：主 `#ffffff`、次要 `#666666`。
- **分隔线 hairline**：`#333333`（hover `#555555`）；不要用盒、用 hairline 分层。
- **强调色**：单一蓝 `#4285f4`（深色）/ `#1967d2`（浅色）。**禁止红/绿/其他色相**表达状态，错误提示也走蓝 + 文案。
- **圆角**：`2px`（近直角）。**唯一例外**：抽屉返回按钮是 20px 圆角药丸。
- **无投影、无渐变、无拟物**；图标一律 line 风格**内联 SVG**（原型可用 CDN，真实代码必须内联 SVG，禁用 CDN）。
- **字体**：`-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`（中文优先 PingFang/雅黑），**不用 Inter**。
- **导航选中态**：左侧 1px 竖线 + 文字变白，**不是**背景填充/药丸。

> demo 已严格按上述 token 实现（`--bg:#000;--surface:#0a0a0a;--text:#fff;--muted:#666;--hairline:#333;--primary:#4285f4;--radius:2px`），你调整时继续走这些变量。

---

## 2. 当前已实现功能清单（demo 已全部还原）

**v8 入口管理优化（真实代码 T11–T14）**
- 三 Tab：文件夹 / 启动（软件）/ 网址，对称工具栏（搜索 + ＋ 添加 + 管理）。
- 搜索过滤（跨组实时）；分组折叠（组头 ▸ 收起组体）；**整段折叠**「全部入口 →」一键收起当前 Tab 全部分组。
- 选择模式：卡片左上勾选 → 批量删除；分组重命名（同步入口 `group` 字段）；拖拽卡片改分组。
- 卡片打开箭头（仅文件夹卡）：用资源管理器打开该路径。
- 抽屉：文件夹卡主点击打开抽屉，**文件夹就地进入子目录、文件才打开**；返回栈支持多级。

**UX 防抖（T19–T21，本次重点相关）**
- 卡片点击命令下发后进入 `.card.loading`：**置灰 + `pointer-events:none`（防重复点击）+ 主蓝旋转圈 `.card-spinner`**。
- 触发点：软件卡主点击 `launchApp`、网址卡主点击 `openUrl`、文件夹卡箭头 `openEntry` 三处包进 `withCardLoading`。
- 加载文案已移除（T21），**仅保留转圈**。这是用户明确要的："有转圈动画就够了，不必加加载中文案"。

---

## 3. 迭代铁律（接手即须遵守）

1. **只改示范 HTML，不碰项目任何代码**：你本次唯一工作对象是 `ui/优化阶段2/workbench-当前UI快照-demo.html`（及其衍生示范文件）。**严禁读写 `F:\workbench\localhost\` 下任何文件、严禁改 `modules/*.py`、严禁引入新依赖、严禁碰 `.workbuddy/`/git 仓库结构**。你产出的是一份「前端示范 HTML」供 PM 参考，不是要直接改真实项目。
2. **示范 HTML 须保留全部交互结构**：真实前端 T11–T21 的功能（搜索/编辑/分组/抽屉导航/loading 防抖等）在你的示范 HTML 里都要保留并可交互，不得为美观而删减或改坏。这样 PM 才能据此把等价视觉改动映射回真实代码。
3. **`§8` 抽屉机制仍搁置**：`DESIGN.zh.md` 写的是"覆盖式浮层"，demo/真实代码实际是"挤开式重排"（`padding-right` 推开主区）。**目前以代码中实际行为为准，不要为对齐规范而重做抽屉**。待用户拍板再定。
4. **不污染既有工作流**：这是 workhub/maopao 仓库体系外的独立 `localhost` 项目，改 UI 别去动 `modules/*.py`、别引入新依赖、别改 `.workbuddy/` 之外的仓库结构。
5. **保留版本对比**：新版本另存为 `-vN` 或新文件名放 `ui/优化阶段2/`，**原 demo 留在目录里**供对比，不要覆盖。
6. **声称须有证据**：你说"改好了"必须是本轮实跑（浏览器实测或至少 node 语法校验 + 结构 diff）；纯静态推断要说清。
7. **回传 PM，由 PM 落回代码**：你在示范 HTML 上的调整完成后，把"改了哪些样式/结构、视觉前后对比、对应真实前端哪一段"写成简短小结回给 PM。**把示范 HTML 落回 `localhost/static/index.html` 并同步台账，是 PM 的职责，不是你（UI agent）的**——你不要、也不需要碰那些文件。

---

## 4. 如何本地预览 / 验证

- **看 demo（无需后端）**：双击 `ui/优化阶段2/workbench-当前UI快照-demo.html`，或浏览器打开。点卡片看转圈防抖、开抽屉进子目录、搜分组、折叠，全部可交互。
- **看真实前端（需后端）**：
  ```bash
  cd F:\workbench\localhost
  python serve.py
  # 浏览器访问 http://127.0.0.1:8765
  ```
- **JS 语法自检**（改完前端后跑）：
  ```bash
  node -e "const fs=require('fs');const h=fs.readFileSync('F:/workbench/localhost/static/index.html','utf8');const m=h.match(/<script>([\s\S]*?)<\/script>/);new Function(m[1]);console.log('OK')"
  ```

---

## 5. 当前已知待确认（来自 STATUS.md，勿私自删）

- **抽屉机制**（挤开式 vs 覆盖式）：冲突未拍板 → 以代码实际行为为准，先别动。
- **启动 Tab 添加按钮**：mira2_v2 基线有「添加软件/添加书签」虚线卡；v8 优化 demo 已补「＋」图标按钮（标题随类型变「添加软件/添加网址」）。如需补回虚线卡样式待定。
- **v1.0 文档标注**：`F:\workbench\ui\工作台 UI 设计规范 v1.0.md` 已落后于定稿，建议加「已过期，以 DESIGN.zh.md 为准」。

---

## 6. 本轮 PM 已做 + 你接下来做

PM 已完成：从真实 `index.html` 提炼出 `workbench-当前UI快照-demo.html`（含全部 v8 功能 + T19–T21 loading 防抖），并校验 JS 语法；现又经 T23 修复（mock `/api/manifest` 返回结构对齐真实后端数组），demo 双击即可正常渲染预览。

你接下来（**只围绕示范 HTML，不碰项目代码**）：
1. 双击打开 demo，对照 `DESIGN.zh.md` 做视觉走查（间距/hairline/对比度/动效）。
2. 在你的示范 HTML 上做 UI 调整（基于 `workbench-当前UI快照-demo.html` **另存新文件**，如 `-vN` 或带主题名，不覆盖原 demo）。
3. 保持示范 HTML 中全部交互（搜索/编辑/分组/抽屉/loading 防抖）可用。
4. 回 PM 一份"改了哪些样式/结构 + 视觉前后对比 + 对应真实前端哪一段"小结。
   注：把改动落回 `localhost/static/index.html` 与同步台账，由 **PM** 负责，你不需要也不应该碰那些文件。

**不要提交 `ui/优化阶段2/` 到 git**（按约定 UI 交付物不进仓库，台账与文档才进）。你产出的示范 HTML 是给 PM 参考用的，放在本目录即可，不必（也不得）进仓库。
