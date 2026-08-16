# T28 — 优化阶段2 demo 启动项主点击直接打开 + 详情按钮（v6）

## 背景
v5 把 app/url 卡片主点击改成"打开详情抽屉"，牺牲了一步启动/打开的便利。用户要求兼容"点击直接打开"的需求，即两种行为并存：主点击一步启动，同时仍能看路径/注释/添加日期。

## 方案
- **主点击 = 一步打开**：恢复 app/url 卡片主点击直接 `launchApp`/`openUrl`（用 `withCardLoading` 包裹，保留转圈防抖），文件夹卡片主点击仍开文件夹抽屉。
- **新增「详情」图标按钮**：仅 app/url 卡片 hover 时显示（`card-info`，line 风格 info SVG，位于右下 `right:38px`，与 folder 的 card-open 同位，避免与删除挤叠）。点它才打开启动项详情抽屉（路径 / 注释 / 添加日期 + 启动按钮）。
- 两种路径都能启动：主点击一步到位；详情抽屉内的「启动/打开网址」按钮作为次级入口保留。

## 改动
- CSS：新增 `.card-info` / `.card.sm .card-info`，icon 描边均主蓝 hover，无新色相。
- ICON 对象新增 `info`（圆 + i）。
- `buildCard`：app/url 加 `card-info` 按钮并绑定 `openLaunchDrawer`；主点击恢复 `withCardLoading` 直接启动/打开。

## 验证
- node 抽 `<script>` 用 `new Function` 编译通过。
- grep 确认 `card-info` 出现 5 处（CSS×3 + HTML 按钮 + JS 绑定）。
- 未做浏览器实渲，PM 双击 v6 验收。

## 局限
- 同 v5：启动项详情抽屉为纯前端 mock，真实后端 `entries.json` 需补 `note`/`added` 字段才能落回。

## 待 PM 落回真实前端要点（F3 · 新功能）
- **落回位置**：`localhost/static/index.html`（`buildCard` 按钮 + 主点击逻辑）。
- **步骤**：
  1. 仅 app/url 卡 hover 显示 `.card-info`（info line SVG，右下 `right:38px`，与 folder 的 card-open 同位避免与删除挤叠），绑定 `openLaunchDrawer`（来自 F2）。
  2. 主点击恢复 `withCardLoading` 包裹 `launchApp`/`openUrl`（兼容 T19 防抖）；文件夹卡主点击仍开文件夹抽屉。
  3. 详情抽屉内「启动/打开网址」按钮作为次级入口保留。
- **验收**：hover 出 info 图标、点它出详情抽屉（路径/注释/添加日期）；主点击直接启动/打开带转圈防抖；两种入口都能启动；文件夹卡行为不变。
