# T33 — fix: 优化阶段2 卡片底部操作栏按参考图重排（qiaomu-v2）

- 类型：fix / 原型视觉打磨（UI 交付物，不进 git）
- 涉及文件：`ui/优化阶段2/workbench-整体优化-qiaomu-v2.html`
- 参考：用户截图 `clipboard-2026-08-16T13-45-43-416Z-38514c0d.png`

## 问题
qiaomu-v1 的卡片底部操作栏方向对（左类型标签、右按钮横排），但：
1. 分隔线默认透明、hover 才显，参考图中分隔线常驻；
2. 类型标签是普通 12px 灰字，参考图中是带边框的药丸标签；
3. 操作按钮默认完全隐藏，hover 才显，且无统一"打开/详情"图标语义；
4. 卡片 padding 20px 偏大，标题与 star 间距偏松。

## 改动
1. 卡片 padding 从 20px 收紧到 16px（.sm 14px），整体更紧凑。
2. `.card-actions` 分隔线常驻 `border-top:1px solid var(--hairline)`。
3. `.ca-type` 改药丸标签：11px 字、hairline 边框、2px 圆角、`padding:3px 7px`。
4. 操作按钮默认弱显（opacity .55），hover 卡片时显全；尺寸 28px 热区 + 16px 图标，间距 2px。
5. 新增 `ICON.external`（方块带右上角箭头），app/url 详情按钮统一用这个图标；folder 保留箭头图标。
6. 标题加 `padding-right:28px` + `letter-spacing:-.01em`，避免与右上角 star 重叠。
7. star 图标尺寸从 24px 收到 20px，容器仍 24px，与参考图比例一致。

## 验证
- node 抽 `<script>` 语法校验通过。
- grep 确认：`ICON.external` 已接入、`ca-type` 药丸样式就位、卡片 `padding:16px` 就位。
- 未做浏览器实渲（沙箱无浏览器），需用户本机双击验收。

## 待 PM 落回真实前端要点
1. 若落回 `localhost/static/index.html`，需同步调整 `.card-actions` / `.ca-type` / `.ca-btns` 样式。
2. app/url 的"详情"图标建议复用新增 `external` SVG；该图标语义同时表示"打开/详情"，点它出抽屉，主点击仍一步启动。
3. 若后端已有自定义类型标签样式，需评估是否统一成药丸。

## 验收标准
- [ ] 启动 Tab 卡片与参考图布局一致：标题左上、分组在标题下、star 右上、底部分隔线、左下药丸类型标签、右下三图标（编辑/打开/删除）。
- [ ] 三个 Tab 的卡片均不拥挤、不重叠。
- [ ] 主点击仍一步启动/打开，详情抽屉、拖拽插入线、loading 态保留。
