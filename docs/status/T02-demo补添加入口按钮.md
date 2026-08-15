# T02 — demo 补「添加入口」按钮（文件夹 Tab）

- **做了什么**（按文件列出改动）
  - 文件：`F:\workbench\ui\优化阶段\workbench-入口管理优化-demo.html`
  - 用户指文件夹 Tab 缺「添加入口」按钮（搜索/编辑/分组都有，唯独缺添加）。根因：`.add-card` CSS 已定义却没在 HTML 渲染（demo 的 `renderCards()` 从不 append 添加卡）。
  - 复用现有 `#edit-form` 弹窗承载「添加」：新增 `openAdd(type)`（mode=add、字段清空、标题「添加入口」）+ `mockAdd(type,payload)`（push 新项，默认 `fav:false` 落全部入口区）。
  - 提交处理器按 `form.dataset.mode` 分支：add→`mockAdd`，edit→`mockUpdate`；保存后 `renderFolder(); renderLaunch()` 整块重渲染。
  - `.add-card` 补 `width:100%; margin-top:16px; gap:6px`，使其在「全部入口」分组区末尾整行显示；`renderFolder` 末尾向 `#folder-all-groups` append 「+ 添加入口」虚线卡。
  - 后端对齐扩展：除已约定的 `POST /api/<type>/update` 外，需新增 `POST /api/<type>/create`（demo 用 `mockAdd` 打印 `create` 日志示意）。
  - 跑 `node` 内联脚本校验内嵌 JS 语法通过。

- **关键决策及理由**
  - **为什么复用编辑弹窗而不是新建弹窗**：添加与编辑本质同一数据流（名称/路径或地址/分组三字段），共用一个弹窗 + 一个提交处理器能演示"写后整块重渲染"的正确模式，从根避开早期真实前端"改完不重拉"的 bug（见 D04）。
  - **为什么默认 `fav:false`**：新加的入口不应自动进常用区，避免常用区超过上限（文件夹 8）被撑乱；交给用户自己点 ☆ 提升。

- **发现的新问题**
  - 启动 Tab（app/url）的「添加软件/添加书签」按钮 demo 同样没带（基线 mira2_v2 有 alert 版），本次只补了文件夹，未动启动。

- **遗留与未做**
  - 启动 Tab 添加按钮未补（用户未要求，已提示待定，见 STATUS「待你确认」）。
  - 真实后端的 `/api/<type>/create` 仅 demo 示意，未实现。
