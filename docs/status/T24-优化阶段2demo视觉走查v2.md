# T24 — 优化阶段2 demo 视觉走查（v2）

- 类型：docs / 原型视觉走查（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo-v2.html`（由 `workbench-当前UI快照-demo.html` 另存，不覆盖原 demo、不碰 localhost/）
- 背景：UI agent 基于 T22 真实前端快照 demo，对照 `DESIGN.zh.md` 做视觉走查，修正违规硬编码色与对称/可读性问题。
- 要点：
  - `.hero-path` 内联 `#444` → 新增 token `--path`（暗 `#444` / 浅 `#999`），**视觉不变**：DESIGN §415 本就定 `#444`，§498 禁内联 hex，故 token 化而非改色。
  - `.file-row:hover .f-name` 内联 `#cccccc` → `var(--text)`（违规色，修正为 token，hover 更亮）。
  - caret 展开▾/收起▸ 方向修正（原 expanded=▶ collapsed=▲ 反直觉）。
  - 启动 tab 常用软件/网址 fav 后补 `<hr class="divider">`，与文件夹 tab 的 fav/all 分隔对称。
  - 加 `:focus-visible` 主蓝描边（仅键盘聚焦，鼠标无影响，a11y）。
- 验证：node 抽 `<script>` 编译 OK；grep 确认违规内联 hex 仅剩 `::selection`/`modal-ok` 蓝底白字（非新色相）。未浏览器实渲（沙箱无浏览器），PM 双击 v2 确认。
- 台账：新增 T24 分片并更新 `docs/STATUS.md` 索引；本工作不进 localhost/、不进仓库（本次经用户授权由 UI agent 一并补录）。
