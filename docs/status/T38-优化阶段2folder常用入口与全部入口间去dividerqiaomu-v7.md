# T38 — 优化阶段2 folder tab 常用入口与全部入口间去 divider（qiaomu-v7）

## 状态
- **类型**：fix / 原型布局打磨（UI 交付物，不进 git）
- **commit**：无（原型迭代）
- **结果**：✅ 完成
- **交付文件**：`ui/优化阶段2/workbench-整体优化-qiaomu-v7.html`（从 qiaomu-v6 复制）

## 用户反馈
- 截图黄框框出 folder tab「常用入口」与下方搜索工具栏之间的横线，质疑"为什么这条线一直存在，是没法删除隐藏吗"。
- 根因：T37 只处理了 hero 与「常用入口」之间的分隔感，保留了 `<hr class="divider">`（位于 `#folder-fav` 与 `#folder-toolbar` 之间）。

## 改动
- 删除 folder tab 中的 `<hr class="divider">`。
- `#folder-toolbar` 加 `margin-top:24px`，用留白替代 divider 做「常用入口」与「全部入口」区的视觉分隔。
- `.divider` CSS 保留但加注释说明 folder tab 已弃用，以备其他场景复用。
- 文件标题与 CSS 注释更新为 qiaomu-v7。

## 保留
- launch tab「快捷启动」大标题 + 搜索/＋/管理工具栏同行布局。
- 288px 固定宽卡片、star/arrow 微调、右键菜单、主点击行为、hover 边框分层、DESIGN token。

## 验证
- `node` 抽取 `<script>` 用 `new Function` 编译通过。
- `grep` 确认 `<hr class="divider">` 在 qiaomu-v7 中零残留。
- 未浏览器实渲。

## 关联
- 前序：T37（qiaomu-v6：folder 去 hero 与常用入口间分隔线感 + launch 工具栏同行）。
