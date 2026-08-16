# T30 — fix: 优化阶段2 demo 卡片排版按 DESIGN.zh.md 规范重做（v7 修订）

- 类型：fix / 规范对齐（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-当前UI快照-demo-v7.html`
- 不计入 feat 清单（属布局/视觉打磨）
- 前置：T29（v7 初版方向错误，用户验收「效果太糟糕」，本任务推翻重做）

## 用户反馈与根因（读 DESIGN.zh.md 后定位）
T29（v7 初版）强行"在 240px 内放大按钮 + info 常驻 + 字重突出"，导致角落更挤、垂直不对齐。重读规范发现两处**踩线**：
1. **`star-toggle` 规范是 24px**（DESIGN §star-toggle size:24px），初版 14→16px 仍偏小，这是"按钮太小"的真正根因。
2. **§338 严禁靠字重堆叠**区分层级——初版给 hot 卡 `font-weight:600` 违规。
3. **§352 入口网格锁死 `minmax(240px,1fr)` gap16px**——"按频率变占地大小"在规范内不成立；规范"常用入口"是统一 entry-card，差异靠信息/颜色，不靠大小。

## 方案（严格对齐规范）
1. **star 改 24px**（`star-toggle` 规范），常驻右上，选中变蓝 `#4285f4`；SVG 内联 24px。
2. **操作按钮（edit/info/del/open）重做**：16px 图标（规范小号）+ **32px 热区容器**（flex 居中 SVG，规范 §477 触控目标 ≥32px），解决"戳不准"且不漂移；**hover 显示**，右下角 `info + del` 横排一行，右上 `edit` 在 star 左侧——避免四角散乱拥挤。
3. **频率分层合规化**：去掉字重/字号差异；高频/收藏卡（`hot`）改用 **`background:var(--surface)`（#0a0a0a）略亮于 bg(#000)** 作颜色层级突出（§270 黑+hairline+一点蓝，层级靠 color），占地不变（240px 锁死）；`c-meta` margin-top:8px 信息更舒展。
4. **网格/圆角/padding 不动**：维持 `minmax(240px,1fr)` gap16、2px 圆角、launch-card 16–20px padding（DESIGN §347/§352/§entry-card/§launch-card）。
5. JS：保留 `buildCard` 的 `hot` 类驱动分层；保留 `loadFav` 默认预置 5 常用项作频率代理（仅 demo localStorage），使打开即见「高频区(surface 亮) vs 全部区(纯黑)」对比。

## 待 PM 落回真实前端要点
- star 24px、操作按钮 32px 热区、hover 横排——属**规范修复**，建议 PM 全站统一（不止启动 Tab）。
- 高频卡颜色层级用 `surface`，不引入新背景块、不破暗色极简。
- 真实"使用频率"仍需后端 `usage` 字段（与 F2 合并 schema 变更），排序按 `usage` 降序；当前 demo 用收藏代理。

## 验证
- node 抽 `<script>` 编译 OK。
- grep 确认：`.star{...width:24px`×1、`.card.hot{background:var(--surface)}`×1、旧的 `padding:6px` 按钮块已清除（仅剩 drawer 胶囊/批量栏既有 6px 14px，合规）、`font-weight:600` 已清零。
- 未浏览器实渲（沙箱无浏览器），需 PM 本机双击 v7 验收观感。

## 关联
- 推翻 T29 初版；前置 T24（视觉规范）/ T27（详情抽屉）/ T28（详情按钮）
- 本工作不进 `localhost/`、不进仓库；demo 按约定不纳 git，仅台账提交。
