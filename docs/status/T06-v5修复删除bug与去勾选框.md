# T06 — v5：修复删除 bug + 去勾选框

> 分片只增不改。对应 `docs/STATUS.md` 进度表「入口管理优化 demo（…）」行与已知缺陷 D06。

## 触发

用户在 v4 实测发现：选择模式下点「删除」、以及单条 hover 的「X」删除都**无法删除卡片**；同时勾选框与卡片标题文字重叠。
经 Ask 模式静态走查，定位根因并给出方案，用户说「go」进入 Craft 模式落地为 v5。

## 根因（删除失效）

`FOLDER / APP / URL` 用 `const` 声明，但 `delEntry()` 与 `batchDelete()` 内部做了 `FOLDER = FOLDER.filter(...)` 之类的**重新赋值**，运行时抛 `TypeError: Assignment to constant variable.`，函数中断、数组未变、卡片不消失。
单条删除与批量删除共用同一错误，所以两种都失效。
（对比：待办 `TODO` 是 `let`，所以待办删除正常 —— 印证是声明关键字问题，不是交互设计问题。）

## 改动清单（从 v4 复制 → v5，不覆盖旧版）

文件：`F:\workbench\ui\优化阶段\workbench-入口管理优化-demo-v5.html`

1. **修 bug（核心）**
   - `const FOLDER` → `let FOLDER`
   - `const APP` → `let APP`
   - `const URL` → `let URL`
   - 删除逻辑 `FOLDER = FOLDER.filter(...)` 等现在可正常执行。

2. **去勾选框（采纳用户建议：高亮已能表达选中，勾选框多余且重叠）**
   - 删除 `.card-check` 的 CSS 块（含 `.card.select-mode .card-check` 等）。
   - `cardHTML()` 移除左上角勾选框 `<span>` 与 `select-mode` class；选择态只靠 `.card.selected` 蓝色边框。
   - `bindCard()` 移除 `querySelector('[data-check]')` 与勾选框的 `onclick` 绑定；管理模式下点击卡片主体即 `toggleSelect(type,key)`。
   - 顶部交互注释同步更新。

3. **保留项（未动）**
   - 「管理」按钮进入/退出选择模式。
   - 底部批量操作条：`已选 N 项 / 全选可见 / 取消 / 删除`（仅一次 confirm）。
   - 分组头部「全选」切换整组选中。
   - 单条 hover 删除 `.card-del` 保留，与批量模式并存。
   - 选择态视觉：仅 `border-color: var(--primary)`，无新色、零文字，符合暗色极简。

## 验证

- `node -e "new Function(<script>)"` 语法校验：通过（仅静态，非运行时）。
- grep `.card-check / select-mode / data-check / const FOLDER|APP|URL`：原型内零残留（仅 待办 `.check` 的 `data-check` 是另一机制，无关）。
- ⚠️ **未做浏览器实跑**：批量删除/单条删除的最终可用性需在浏览器内点一次确认；本机沙箱 FS 限制（D05）下建议本地直接打开 v5 文件验证。

## 影响面 / 风险

- 仅原型文件变更，真实前端 `localhost/static/index.html` 未动。
- 选择交互更简洁：管理模式下卡片即点击区，原"点卡片开抽屉"在管理模式下临时让位给"选中/取消选中"，符合选择模式惯例。

## 下一步

- 浏览器实跑确认删除恢复（单次选中删除 / 全选可见删除 / 分组全选删除）。
- 待拍板项仍保留：启动 Tab 添加按钮、抽屉机制（挤开式 vs 覆盖式）。
