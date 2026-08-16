# T25 — 优化阶段2 demo 拖拽修复 + 方案A 插入线（v3）

- 类型：fix（mock bug 修复）+ **feat（新功能示范：拖拽改分组补齐 + 插入线放置反馈）**（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo-v3.html`（由 v2 另存，不覆盖、不碰 localhost/）
- 背景：用户截图报 `移动失败：Cannot read properties of undefined (reading 'findIndex')`，且原整组蓝虚线框 `.drop-target` 观感不佳。
- 根因：`api()` mock 路由解析 type 索引错 `path.split('/')[1]`（对 `/api/folder/update` 取到 `'api'`）→ `DB[t]` 为 undefined，4 处（rename-group / update / add / delete）同病；导致拖拽分组/增删改/重命名全部失败（非功能漏写，是 mock 解析 bug；真实后端无此解析不受累）。
- 修复：① 4 处 `split('/')[1]` → `[2]`；② 方案 A 拖拽插入线替换丑蓝虚线框——删 `.drop-target` 整组 outline，改卡片级插入线 `.card.drop-before::before`/`.drop-after::after` 顶/底 2px 主蓝实线（gap 16px 取 ±9px 居中）+ 极淡 `rgba(66,133,244,.06)` 背景；drag 事件从 `group-body` 迁到每张 `card`，按 `ev.offsetY` 判 before/after，`dragleave` 移除类修闪烁，`drop` 调 `onDropGroup(type,id,item.group||'未分组')`；新增 `curDragId` 屏蔽拖到自身显示插入线；body 保留 dragover/drop 作整组兜底（无蓝框）。
- 局限：方案 A 落点提示到"目标组"，当前数据模型无组内 order 字段，同组内拖拽不调顺序，仅改 group 归类。
- 验证：node 抽 `<script>` 编译 OK；grep 确认 `.drop-target`/`split('/')[1]` 零残留、插入线 class 接入。未浏览器实拖（沙箱无浏览器），PM 双击 v3 验证。
- 台账：新增 T25 分片并更新 `docs/STATUS.md` 索引；本工作不进 localhost/、不进仓库（本次经用户授权由 UI agent 一并补录）。

## 待 PM 落回真实前端要点（F1 · 新功能）
- **落回位置**：`localhost/static/index.html`（前端拖拽逻辑）；`localhost/modules/core.py` 的增删改后 group 字段已落盘，无需改。
- **步骤**：
  1. 删除整组 `.drop-target` 蓝虚线框样式（v8 现有），改卡片级插入线：`.card.drop-before::before{content:'';position:absolute;top:-9px;left:0;right:0;height:2px;background:var(--primary)}` 与 `.drop-after::after`（bottom:-9px）；gap 16px 取 ±9px 居中。
  2. drag 事件从 `group-body` 迁到每张 `card`，`dragover` 按 `ev.offsetY < card.height/2` 加 `drop-before`/`drop-after`；`dragleave` 移除；`drop` 调 `onDropGroup(type,id,item.group||'未分组')`。
  3. 新增 `curDragId`：拖拽开始记被拖卡 id，`dragover` 时若 `id===curDragId` 不显示插入线。
  4. `group-body` 保留 `dragover`/`drop` 作整组兜底（无蓝框）。
- **验收**：拖 app 卡到「3D」组名处显示主蓝实线、松手即把该卡 group 改为「3D」并重渲染；跨类型（folder↔app）不触发；无蓝虚线框残留。
- **已知局限**：数据模型无组内 order 字段，同组内拖拽不调顺序，仅改 group 归类（如需组内排序需后端加 order 字段，暂不在本期范围）。
