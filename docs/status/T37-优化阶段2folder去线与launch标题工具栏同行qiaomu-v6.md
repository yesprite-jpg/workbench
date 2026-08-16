# T37 — 优化阶段2 folder tab 去分隔线 + launch tab "快捷启动"大标题与工具栏同行（qiaomu-v6）

## 类型
fix / 原型布局打磨（UI 交付物，不进 git）

## 涉及文件
`ui/优化阶段2/workbench-整体优化-qiaomu-v6.html`（从 qiaomu-v5 复制）

## 用户反馈
1. folder tab 截图黄框：hero 区与「常用入口」之间有一条多余分隔线要去掉。
2. launch tab 截图：当前单独一行的超大搜索输入框与右下角的「＋/管理」按钮排版有问题，要求搜索栏与按钮放在同一行；并参考 folder tab 加一个大标题「快捷启动」。
3. 结合 `DESIGN.zh.md` token 微调。

## 改动
- **folder tab 去线感**：
  - 确认 qiaomu-v5 已删除 hero 与「常用入口」之间的 `hr.divider`，但「常用入口」标题仍用 `margin-top:48px` 形成强烈区域分隔。
  - 把「常用入口」block-title 的 `margin-top` 从 `48px` 收至 `24px`，让标题直接衔接 hero。
  - 给 `#hero` 加 `margin-bottom:8px`，整体保持紧凑、无额外水平分隔线。
- **launch tab 重构**：
  - 删除原来占据整行的 `#launch-input` 大输入框。
  - 在 `tab-launch` 顶部新增 `.launch-hero`：52px 大标题「快捷启动」+ 13px meta「搜索并启动软件 / 打开网址」。
  - 把搜索功能收进 `#launch-toolbar`：`.entry-search`（placeholder="搜索软件/网址…"）+ `add-btn icon-only` + `manage-btn`，三者在同一行，左搜索右按钮，与 folder tab 的 `entry-toolbar` 结构一致。
  - `#launch-toolbar` 去掉 qiaomu-v5 的 `justify-content:flex-end`，恢复默认 `flex-start` 让搜索栏占满左侧。
  - 「常用软件与网址」block-title 上移至工具栏下方，`margin-top:32px`。
- **事件迁移**：把原 `#launch-input` 的 `input`/`keydown` 监听迁移到 `#launch-search`，保留实时过滤与回车精确匹配启动功能。
- **样式清理**：删除 `.launch-input` 相关 CSS；新增 `.launch-hero{margin-bottom:24px}` 与 `#hero{margin-bottom:8px}`。

## 保留
288px 固定宽、卡片 star/arrow 位置与大小、右键菜单、主点击一步启动/打开、hover 边框分层、抽屉逻辑、DESIGN 纯黑/单蓝/2px token。

## 验证
- node 抽取 `<script>` 用 `new Function` 编译通过（无语法错误）。
- grep 确认 `launch-input` 零残留、`快捷启动` 标题与 `#launch-search` 工具栏就位。
- 未浏览器实渲。

## 未纳入
- §8 抽屉机制（挤开式 vs 覆盖式）仍搁置。
- 添加入口虚线占位卡（规范 §5.2）未纳入，落点待 PM/用户拍板。
