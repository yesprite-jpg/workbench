# T32 — 优化阶段2 整体 UI 打磨（qiaomu-design 工艺吸收 · 锁定 token 不动）

- 类型：fix / 原型整体打磨（UI 交付物，不进 git）
- 来源：用户要求结合 `F:\workbench\.workbuddy\skills\qiaomu-design` + `F:\workbench\DESIGN.zh.md` 整体优化一版 UI
- 状态：✅ 完成
- 提交：无（原型迭代，仅台账提交）
- 相关：T24–T31（v2–v7c 示范 demo）

## 设计读取（按 qiaomu skill）
- **读取为**：本地效率工具三 Tab 工作台，面向用户本人，用 Linear/极简精确语言，倾向暗色专业（单蓝强调）。
- **三拨盘**（功能页映射）：视觉冒险度 5/10（克制、不炫技）、动效强度 4/10（仅反馈与转场）、信息密度 6/10（保留呼吸感、控件清晰）。
- **冲突裁决**：qiaomu 通用禁令「❌纯黑 #000」「❌系统默认字体」与本项目已锁定 DESIGN.zh.md 铁律（纯黑画布 / 单蓝 #4285f4 / 系统字栈 / 2px 圆角 / 无阴影渐变）直接冲突。**以 DESIGN.zh.md 为权威，锁定 token 一律不动**；仅吸收 qiaomu 不冲突的工艺原则。

## 吸收的工艺改动（top 问题修复）
1. **层级/一致性**：`.eyebrow` 从 13px 普通改为 11px 大写 + 2.5px 字距，对齐 DESIGN eyebrow token（§414）；启动 Tab「常用」区补 `block-title` 标题，三 Tab 区块语言统一。
2. **状态完整（qiaomu 强项）**：新增空状态——待办为空、搜索无结果（文件夹/启动）均给一句弱化文字提示（DESIGN §440）；首屏 `refreshAll` 加 `init-loading` 轻微降透明，避免整页空白突跳。
3. **交互细节**：补 `:active` 按压反馈（按钮 `scale(.97)`、卡片 `scale(.992)`，DESIGN 允许 transform 过渡）；输入框聚焦边框由灰改为**主蓝**（DESIGN §449 强调=蓝），作为签名蓝点。
4. **对齐**：`body` 加 `font-variant-numeric:tabular-nums`，计数/日期/状态数不再跳动。
5. **Hero 记忆点**：文件夹 hero 标题由硬编码「项目资料」改为数据驱动 `esc(hero.name)`，更鲁棒。
6. **Harden**：加 `prefers-reduced-motion` 兜底；`@media (max-width:900px)` 收窄侧栏/主区 padding、网格下限，防横向溢出（桌面优先，移动断点待 PM 拍板）。
7. **DESIGN 合规修正**：拖拽高亮 `rgba(66,133,244,.06)` 透明层 → 改主蓝描边（§463 禁 rgba 模拟层级）。

## 未动（边界）
- 锁定视觉 token（纯黑/单蓝/系统字栈/2px/无阴影）一律保留。
- 既有交互（选择模式、批量删、拖拽改分组、详情抽屉、loading 转圈）全部保留。
- 抽屉机制 §8 仍搁置（覆盖式浮层现状）。

## 待 PM 落回真实前端要点
- 将以上 CSS/JS 改动 diff 到 `F:\workbench\localhost\static\index.html`：eyebrow 样式、空状态渲染、active 反馈、输入聚焦主蓝、tabular-nums、reduced-motion、窄屏媒体查询、拖拽高亮去 rgba。
- 验收：按 DESIGN 验收清单逐条比对，重点确认纯黑底、hairline 分隔、2px 圆角、单一蓝、无阴影渐变、导航选中细竖线未被破坏。
