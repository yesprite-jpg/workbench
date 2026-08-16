# T23 — 修复优化阶段2 demo 打开后近乎空白（mock manifest 返回结构错误）

- 类型：fix（demo 数据层 bug，非真实前端问题）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo.html`（行 481，UI 交付物，不进 git）
- 背景：用户打开 T22 新建的 demo，反馈"差那么多东西"——页面近乎空白、缺导航与卡片。
- 根因：`api('/api/manifest')` 的 mock 返回 `{tabs: TABS}`（对象），但真实后端 `GET /api/manifest`（`localhost/modules/__init__.py:get_tabs()`）直接 `json.dumps` 返回**数组**，前端 `renderNav(tabs){ tabs.forEach(...) }` 也按数组处理。对象没有 `forEach` → `renderNav` 抛 `TypeError` → `refreshAll` 的 try 捕获后中断，**FOLDER/APP/URL/TODO 全未赋值**，侧栏导航与全部卡片未挂载 → 看起来"缺一堆东西"。
- 修复：把 mock 改为 `if(path === '/api/manifest') return TABS;`（与真实后端一致）。
- 验证：**自建轻量 DOM 桩在 node 里真跑 `refreshAll()`**——修复前抛 `tabs.forEach is not a function`，修复后整条 init 链路（renderNav→renderFolder→renderLaunch→renderTodo→openDrawer）无任何抛错，输出 `OK: init executed without throwing`。另已逐项核对：函数定义、DOM id、CSS 选择器（239 行 0 缺失）、其余 mock 端点返回结构（list/drawer/open/todo/* 均与原前端消费方式一致）与真实前端 1:1 对齐。
- 诚实边界：桩环境只验证"无运行时报错 + 初始渲染链路跑通"，未做真实浏览器像素级走查；建议用户本机双击打开肉眼确认一次。
- 教训：把真实前端提炼成 mock demo 时，**每个 `/api/*` 的返回结构必须与真实后端逐字段对齐**，不能凭"大概这样"包一层；用 headless 桩跑一遍 init 是最低验证门槛（本机无浏览器也要做）。
- 台账：新增 T23 分片并更新 `docs/STATUS.md` 索引；`ui/优化阶段2/` 按约定不进仓库，仅台账提交。
