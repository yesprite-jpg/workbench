# T26 — 优化阶段2 demo 启动 Tab 合并（v4）

- 类型：docs / 原型结构精简（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo-v4.html`（由 v3 另存，不覆盖、不碰 localhost/）
- 背景：用户反馈启动 Tab 分软件/网址两区，每区带标题+分隔线+搜索工具栏，"很多行很迷惑"；希望减少行数、共用一个搜索栏。判断：保持两区（软件/网址打开行为不同）但只从 UI 减冗余。
- 要点：① tab-launch 结构压成"launch-input → 一个统一 toolbar(launchSearch+launch-add+launch-manage) → 一个合并 #launch-fav grid → 全部软件/网址两个 collapse"，删掉"常用软件/常用网址"标题与 2 条 `hr.divider`；② 新增添加弹窗类型段 `#edit-type-seg`（软件/网址），launch-add 默认 openAdd('app')，弹窗内可切网址、编辑模式隐藏段；③ `renderLaunch` fav 改为软件+网址混合渲染（`renderSimpleCardsMixed`）；④ `launchSearch` 同时过滤 `searchTerm.app/url`；⑤ manage 按钮引用 `app-manage/url-manage` → `launch-manage`（toggleSelMode/batchDelete 同步）；⑥ `#url-collapse{margin-top:28px}` 用间距代替被删的 divider。
- 验证：node 抽 `<script>` 编译 OK；grep 确认 app-add/url-add/appSearch/url-manage 等旧引用清零、launch*/edit-type-seg 链路接入。未浏览器实测（沙箱无浏览器），PM 双击 v4 验收。
- 台账：新增 T26 分片并更新 `docs/STATUS.md` 索引；本工作不进 localhost/、不进仓库（本次经用户授权由 UI agent 一并补录）。
