# T09 · v8 启动 Tab 复用文件夹 Tab 改动（补「＋」添加按钮）

> 状态：✅ 完成（2026-08-15）
> 类型：原型迭代（不 commit，仅写分片；原版 `workbench-入口管理优化-demo-v7.html` 留 `ui/优化阶段/` 供对比）

## 1. 背景 / 为什么做
- 文件夹 Tab 在 v3 起已将「添加入口」并入搜索工具栏（纯 `＋` 图标），并在 v4 精简掉文案。
- 启动 Tab（软件 / 网址）的工具栏此前只有「搜索 + 管理」，**缺添加按钮**——用户要求"把文件夹 Tab 的改动复用进启动 Tab"，即补齐对称的添加入口能力。
- 实测结论：启动 Tab 的搜索、管理/选择模式、批量删除、分组折叠/重命名、拖拽改分组**早已通过共享的 `renderGroups`/`bindCard` 与文件夹 Tab 共用**，唯一缺口就是「添加按钮」。

## 2. 改动点（v8，相对 v7）
- 复制 `workbench-入口管理优化-demo-v7.html` → `workbench-入口管理优化-demo-v8.html`（不覆盖旧版）。
- 软件工具栏（`#app-all-groups` 上方 `.entry-toolbar`）：在搜索框与「管理」之间补 `<button class="add-btn icon-only" id="app-add" title="添加软件" aria-label="添加软件">＋</button>`，绑定 `openAdd('app')`。
- 网址工具栏（`.entry-toolbar`）：同位置补 `id="url-add"`，绑定 `openAdd('url')`。
- `openAdd` 标题随类型变化：`openAdd('app')`→「添加软件」、`openAdd('url')`→「添加网址」、`openAdd('folder')`→「添加入口」；复用同一编辑弹窗（`#edit-modal`）与 `mockAdd`（早已支持 app/url/folder 三种 type）。
- 顶部设计注释同步：注明启动 Tab 工具栏构成。

## 3. 验证（当场证据）
- node 语法校验通过：`new Function(<script>)` 编译无误。
- grep 确认 `app-add`/`url-add`/`openAdd('app')`/`openAdd('url')` 链路齐备，无残留死引用。
- **未做浏览器实跑**（沙箱 FS 限制见 D05），建议本地双击 v8 实测：点软件区 `＋` 是否弹「添加软件」、提交后是否出现在「全部软件」对应分组。

## 4. 影响 / 边界
- 文件夹 Tab 与启动 Tab 现功能对称：工具栏均含「搜索 / ＋添加 / 管理（选择模式 + 批量删除）」。
- 添加后的卡片自动进入「全部入口 →」对应分组；`fav:true` 的会同时进「常用」区。
- 未引入新色、新组件——`add-btn icon-only` 复用 v3 的 `.folder-add` ghost 描边样式（单一蓝 + 2px 圆角）。

## 5. 待确认 / 未做
- 抽屉机制（demo 挤开式 vs 规范覆盖式）冲突仍待拍板。
- 「卡片打开实体文件夹」需求用户已搁置，未动。
- 浏览器实跑验证待用户确认。

## 6. 关联
- 源基线：v7（`T08-v7拖拽卡片改分组.md`）
- 复用机制：`openAdd`/`mockAdd`/`edit-modal`（v2 起）
- 索引：`STATUS.md` 进度表「启动 Tab 添加按钮」行、Task 索引 T09 行
