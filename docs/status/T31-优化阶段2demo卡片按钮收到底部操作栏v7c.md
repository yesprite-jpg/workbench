# T31 — 优化阶段2 demo 卡片按钮收到底部操作栏（v7c）

- 类型：fix / 原型布局修复（UI 交付物，不进 git）
- 来源：用户截图反馈 v7 修订版 star 与 info/edit 在卡片右上角重叠（Blender 卡示例）
- 状态：✅ 完成
- 提交：无（原型迭代，仅台账提交）
- 相关：T29（启动 Tab 卡片排版）、T30（按 DESIGN 规范重做）

## 问题根因
v7 修订版把操作按钮从 14px 放大到 16px 图标 + 32px 热区后，仍把按钮**绝对定位在卡片四角**（star 右上、edit 右上第二、info 右下、del 右下）。240px 宽的 `.card` 单元放不下 24px star + 32px edit 容器 + 名称，导致 star 与 edit/info 视觉上贴在一起/重叠。

## 修复方案
把 `edit / info / open / delete` 全部从四角收到**卡片底部一条操作栏（`.card-actions`）**：
- 左侧放类型标签（软件 / 网址 / 文件夹）。
- 右侧按钮横排，统一 32px 热区、16px 图标，hover 时整行显隐。
- `star` 仍常驻右上（收藏语义强，且是 DESIGN 规范 §star-toggle 独立组件）。
- `.card` 改为 `display:flex;flex-direction:column;min-height:110px`（`.sm` 为 98px），`.card-actions` 用 `margin-top:auto` 固定到底部。
- 卡片 meta 行始终保留高度（app/url 显示分组，无分组时用 `&nbsp;` 占位），避免 hover 显隐时布局抖动。
- 操作栏与按钮的显隐只过渡 `opacity / color / border-color`，不动 `width/height/margin/padding`，符合 `MOTION.zh.md` 动效约束。

## 影响范围
- 仅示范 HTML：`ui/优化阶段2/workbench-当前UI快照-demo-v7c.html`
- 三个 Tab（folder/app/url）的卡片统一采用底部操作栏，视觉一致性增强。
- 主点击行为、详情抽屉、拖拽插入线、loading 转圈、选择模式全部保留。

## 待 PM 落回真实前端要点
1. 将 `.card` 改为 flex column + min-height，保证底部操作栏固定。
2. 新增 `.card-actions` 结构，把 `card-edit / card-info / card-open / card-del` 从 `position:absolute` 改为 flex 子项。
3. 保持 `star` 绝对定位在右上（24px）。
4. 操作按钮 hover 显隐；高频/收藏卡仍用 `.hot` 的 surface 背景区分，不靠字重。
5. 验收：鼠标 hover 任意卡片时，底部操作栏与 star 不重叠、不溢出卡片边界。
