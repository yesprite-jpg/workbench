# T03 — demo 视觉走查 + v2 修正（对照 DESIGN.zh.md）

- **做了什么**（按文件列出改动）
  - 复制 `F:\workbench\ui\优化阶段\workbench-入口管理优化-demo.html` → `workbench-入口管理优化-demo-v2.html` 再改，原版保留对比（用户硬性要求：改动另存不覆盖）。
  - 读 `F:\workbench\DESIGN.zh.md` 全本，逐条对照 demo 截图（用户贴的 `Clipboard_Screenshot.png`）。
  - **D01 修复**：`.add-card` 这个 `<button>` 在 CSS 里只设了 border/color，**没重置浏览器默认 `background`**，深色模式下渲染成白/浅灰，严重违反 `add-card` token。v2 补 `background:transparent; font-family:inherit`。
  - **D02 修复**：四处硬编码色值改走 token —— `.hero-path #444444`→`var(--muted-light)`；`.card-del:hover #ff6b6b`→`var(--text)`；`.file-row:hover .f-name #cccccc`→`var(--text)`；`.modal-err #ff6b6b`→`var(--primary)`（蓝色，错误含义靠文案表达，遵守单一色相铁律）。
  - **D03 修复**：`.group` 之间加 `border-top:1px var(--hairline)` 分隔，去盒化后区块边界更清晰。
  - 同步更新 `F:\workbench\DESIGN.zh.md`：`add-card` token 显式补 `background: transparent` 并加 note（提醒若用 `<button>` 须重置默认 `background/border/font-family`，避免同类坑）。
  - 跑 `node` 内联脚本校验 v2 内嵌 JS 语法通过（仅证明语法合法，非逻辑测试）。

- **关键决策及理由**
  - **为什么另存 v2 而不是改原文件**：用户明确"不要覆盖之前的版本，直接复制出来再改，我需要留版本对比"。这是本项目硬规矩，未来每次原型迭代都须遵守。
  - **为什么错误提示从红改蓝**：`DESIGN.zh.md` 铁律"单一色相，禁用多色状态（不许红）"。红是 demo 作者随手写的，不走规范。改蓝后靠文案（"路径不存在""名称必填"）区分错误，与 MOTION.zh.md 的"错误 toast 不靠颜色"原则一致。
  - **为什么本次不动抽屉布局**：demo 的 `.main.shifted{padding-right:476px}` 实质是挤开式重排，与 `DESIGN.zh.md` §7 写的覆盖式浮层冲突。改动会让 8 个常用入口的 2×4 整齐排版被打乱，故保留截图现状并标记为"待拍板"，不擅自改。

- **发现的新问题**
  - 抽屉机制冲突（见 STATUS「待你确认」）：demo 挤开式 vs 规范覆盖式。这是设计决策层面的真分歧，不是 bug，需用户拍板。
  - `<button>` 默认样式重置是通用坑，已在 DESIGN.zh.md 的 `add-card` token 显式标注，防止后续同类问题。

- **遗留与未做**
  - 抽屉机制未拍板，未改。
  - v2 仅覆盖文件夹 Tab 的视觉；启动 Tab（app/url）的「添加软件/添加书签」按钮本身在 demo 里就不存在（见 T02 遗留），本次未补。
  - 截图只贴了文件夹 Tab，启动/待办 Tab 未做同样走查，可能也有硬编码色值，待用户贴图或下次统一排查。
