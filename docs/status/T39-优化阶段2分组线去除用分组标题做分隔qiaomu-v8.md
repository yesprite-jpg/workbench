# T39 — fix: 优化阶段2 分组线去除，改用分组标题 + 留白做分隔（qiaomu-v8）

- 类型：fix / 原型布局打磨（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-整体优化-qiaomu-v8.html`（从 qiaomu-v7 复制）
- 用户反馈：截图黄框标出「课程」分组上方的水平线（`.group` 的 `border-top:1px solid var(--hairline)`），认为整页分组线太明显、存在感太强；要求参考理想图，去掉线，用分组标题本身做分隔，且"不同组之间行距要处理好、结构化要明显一点"。
- 改动：
  - 删除 `.group` 的 `border-top:1px solid var(--hairline)` 实线分隔；改用纯留白做分组边界。
  - `.group{margin-top:40px;padding-top:0}`（分组之间 40px 留白，结构区分明显）；`.group:first-of-type{margin-top:24px}`（首组接上方 block-title，留白稍小避免顶到标题）。
  - 强化分组标题作视觉锚点：`.group-head{padding:0 0 16px}`（去掉原来的 `12px 0` 上下内边距、底部 16px 接卡片）；`.g-name{font-size:15px;font-weight:600;letter-spacing:-.2px;color:var(--text)}`（从 14px/500 提升到 15px/600，更醒目）；`.g-count{margin-left:2px}` 微调。
  - `.group-body .grid{margin-top:16px}` → `4px`（标题到卡片间距收紧，标题成为明确起点）。
  - 标题（`<title>`）与 CSS 注释（`.group` 段）更新为 qiaomu-v8。
- 保留：caret 折叠箭头、g-rename/g-select、拖拽插入线（`.card.drop-before/after`，与分组线无关）、288px 卡片、star/arrow、右键菜单、主点击行为、DESIGN 纯黑/单蓝/2px token。
- 对齐 DESIGN：未引入 rgba 或新色相模拟层级（§463），仅用留白 + 字重/字号提高分组标题权重，符合"分组标题做分隔"的用户意图。
- 验证：node 抽取 `<script>` 用 `new Function` 编译通过；grep 确认 `.group{border-top` / `.group:first-of-type{border-top` 零残留（即分组实线已彻底移除）。未浏览器实渲，PM 双击 v8 验收行距与结构化观感。
- 台账：新增 T39 分片、更新 `docs/STATUS.md` 索引与进度、补 `changelog/2026-08-16.md`、补每日记忆。仅台账提交，demo 不进仓库。属 fix/布局打磨。
