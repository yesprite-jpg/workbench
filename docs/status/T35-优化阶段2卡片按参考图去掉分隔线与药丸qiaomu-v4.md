# T35 — fix: 优化阶段2 卡片按参考图去掉分隔线与药丸（qiaomu-v4）

- **类型**：fix / 原型视觉打磨（UI 交付物，不进 git）
- **涉及文件**：`ui/优化阶段2/workbench-整体优化-qiaomu-v4.html`（从 qiaomu-v3 复制后修改）
- **用户反馈**：
  - 截图标注左下药丸「文件夹/软件/网址」是多余的，没有产生作用；
  - 截图标注 app/url 卡右下角外部链接图标（↗）换成文件夹 tab 那种 → 箭头；
  - 参考图6排版，把卡片中间那条分隔线去掉。
- **改动**：
  1. 删除 `.card-actions` 底部操作栏容器与 `.ca-type` 药丸类型标签；
  2. 删除卡片中间 `border-top` 分隔线；
  3. 右下角箭头改为绝对定位，统一使用 `ICON.arrow`（→），不再区分 folder 与 app/url；
  4. 加载态样式中 `.card-actions` 替换为 `.card-arrow`；
  5. 标题、CSS 注释更新为 qiaomu-v4。
- **保留**：288px 固定宽、右上角 star、hover 边框明度分层、右键菜单、主点击行为、抽屉逻辑。
- **验证**：
  - `grep` 确认 `card-actions` / `ca-type` 零残留；
  - node 抽取 `<script>` 用 `new Function` 编译通过，无语法错误；
  - 未做浏览器实渲，待 PM 双击验收。
- **台账**：新增 T35 分片、更新 `docs/STATUS.md` 索引、补 `changelog/2026-08-16.md`。
