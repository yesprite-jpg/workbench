# T36 — 优化阶段2 hero 去装饰 + 卡片行距/star/arrow 微调（qiaomu-v5）

- **类型**：fix / 原型视觉打磨（UI 交付物，不进 git）
- **涉及文件**：`ui/优化阶段2/workbench-整体优化-qiaomu-v5.html`（从 qiaomu-v4 复制）
- **用户反馈**：
  1. 黄框里的「最近打开」「继续上次」装饰文字 + hero 与常用入口间的分隔线多余，要求去掉并整体调整板式；
  2. 卡片名称与信息行距太拥挤，要拉大；
  3. star 和箭头要按参考图调整位置和大小；
  4. 全部结合 `F:\workbench\DESIGN.zh.md` token 微调。
- **改动**：
  1. **hero 区去装饰**：删除 `<div class="block-title">最近打开</div>`、删除 hero 内 `<div class="eyebrow">继续上次</div>`、删除 hero 与「常用入口」之间的 `<hr class="divider">`；保留 52px 大标题 + meta + path +「打开 →」按钮，「常用入口」标签上移并以 `margin-top:48px` 与 hero 区形成留白分隔。
  2. **卡片行距加大**：`.c-name` 加 `margin-bottom:6px`；`.c-meta` 去掉紧贴的 `margin-top:2px`，改 `line-height:1.5`、保留 `min-height:20px`；标题 `font-weight` 从 600 回调到 500（对齐 DESIGN `title-md` 500 字重）。
  3. **star 微调**：位置从 `top:16px;right:16px` 改为 `top:18px;right:18px`；svg 从 20px 放大到 22px（容器仍 24px，热区仍 32px）。
  4. **arrow 微调**：位置从 `right:14px;bottom:14px; width:36px` 改为 `right:18px;bottom:18px; width:24px;height:24px`；svg 从 20px 放大到 22px；`stroke-width` 从 2 改回 1.5（line 风格，与参考图一致）。
- **保留**：288px 固定宽、右键菜单、主点击一步启动/打开、hover 边框分层（常用 #555 / 全部 #444）、抽屉逻辑、DESIGN 纯黑/单蓝/2px token。
- **验证**：node 抽取 `<script>` 用 `new Function` 编译通过；未做浏览器实渲。
- **台账**：新增 T36 分片、更新 `docs/STATUS.md` 索引、补 `changelog/2026-08-16.md`、补每日记忆。仅台账提交，demo 不进仓库。
