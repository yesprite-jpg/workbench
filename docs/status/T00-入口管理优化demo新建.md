# T00 — 入口管理优化 demo 新建（搜索 / 编辑 / 分组）

- **做了什么**（按文件列出改动）
  - 新建 `F:\workbench\ui\workbench-入口管理优化-demo.html`（未覆盖原版，未动 `localhost/` 真实应用）。
  - 令牌块完整复制 `mira2_v2.html`：纯黑 `#000` / surface `#0a0a0a` / 蓝 `#4285f4` / 圆角 `2px`。
  - DOM 命名对齐真实 `localhost/static/index.html`：`.card` / `.card-del` / `.star` / `.modal` / `.collapse`。
  - 三新功能：
    1. **搜索**：`#entrySearch` / `#appSearch` / `#urlSearch`，放在各「全部入口/软件/网址」标题区上方；input 按 `data-name` 大小写不敏感"包含"纯客户端过滤，不触盘；无命中卡片的 `.group` 自动隐藏，清空恢复。
    2. **行内编辑**：卡片 hover 出 `.card-edit` 铅笔（显隐同 `.card-del`）；点开 `#edit-form` 弹窗预填 名称 / 路径或地址 / 分组；提交→`mockUpdate` 改本地数组→`console.log('update', payload)`→**整块重渲染**（演示正确写后重拉模式，规避旧真实前端 bug）。
    3. **分组折叠**：「全部入口」按 `item.group` 分块，空 group `''`→「未分组」；每组 `.group-head`（名称+数量+caret）独立收起，caret 旋转 -90°；外层「全部入口 →」仍控制整段显隐。
  - 数据契约假数据：FOLDER/APP/URL 三类含 `group`/`fav`；空 group 归未分组；`fav===true` 进常用（文件夹 2/软件 2/网址 2），其余进全部并按组分块。
  - icon 名（内联 SVG）：folder / rocket / checkSquare / sun / star / starO / x / pencil / plus / chevronDown / file。
  - 后端对齐：演示用 `POST /api/<type>/update {oldKey,name,key,group}`→重拉列表；搜索与分组折叠纯前端。
  - 跑 `node` 内联脚本校验内嵌 JS 语法通过。

- **关键决策及理由**
  - **为什么写独立 demo 而非直接改真实前端**：入口管理优化此前在真实前端引入严重 bug 被回滚（见 D04），本次用原型隔离验证交互，DOM/数据契约对齐真实应用，便于后续 1:1 接真后端。
  - **为什么搜索/分组纯前端**：列表过滤与分组展示不需要落盘，避免无谓 IO，也降低与后端耦合。
  - **为什么"写后整块重渲染"**：早期真实前端 bug 根因是"改完不重拉"，demo 刻意用 `renderFolder();renderLaunch()` 整块重建来演示正确数据流。

- **发现的新问题**
  - `.add-card` 仅定义样式未渲染（导致后续 T02 才补添加按钮）。
  - 启动 Tab 未带添加按钮（同 T02 遗留）。

- **遗留与未做**
  - 添加入口按钮（T02 补）。
  - 视觉走查发现多处硬编码色值（T03 修）。
  - 真实后端 `/api/<type>/update` 未实现，仅 demo 示意。
