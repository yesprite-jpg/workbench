# T22 — 新建优化阶段2 前端快照 demo + UI agent 迭代指引

- 类型：docs / 原型交付（无代码改动）
- 涉及文件：
  - `ui/优化阶段2/workbench-当前UI快照-demo.html`（**新建**，56KB / 54102 bytes）
  - `ui/优化阶段2/HANDOFF-给UIagent-当前前端快照与迭代指引.md`（**新建**）
  - `docs/STATUS.md`（索引 T22 行 + 时间）
  - `changelog/2026-08-16.md`（T22 段）
- 背景：真实功能（v8 全功能 + T19–T21 卡片 loading 防抖）已基本落地，PM 要交回 UI agent 继续调整 UI。为让 UI agent 不依赖 `python serve.py` 即可在浏览器预览/迭代，把当前 `localhost/static/index.html` 提炼成**纯前端 mock 的独立 demo**，并附指引。
- 要点：
  - demo 通过 `new Function` 内嵌 JS 语法校验通过（约 33k 字符，无语法错误）；所有 `/api/*` 替换为前端 mock 数据，双击即可交互（卡片转圈防抖 / 抽屉进子目录 / 搜索 / 分组折叠 / 选择模式均可玩）。
  - 指引文档明确：真实代码真源 = `localhost/static/index.html`（diff 微调、不重做）；demo 仅预览用、不带后端；设计系统 token（纯黑/单蓝/2px/hairline/无阴影无渐变/内联 SVG/系统字体栈）铁律；保全 T11–T21 功能；`§8` 抽屉机制仍搁置以代码实际行为为准；UI 交付物不进 git。
- 验证：node 抽取 demo `<script>` 用 `new Function` 编译校验通过；demo 与真实前端功能清单逐项对照一致（v8 + T19–T21）。未做浏览器实测观感，待 UI agent 打开走查。
- 排除项：按约定 `ui/优化阶段2/`（UI 交付物）**不进 git 仓库**；仅台账（`docs/STATUS.md` + `docs/status/T22-*` + `changelog/2026-08-16.md`）提交。
