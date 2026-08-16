# T27 — 优化阶段2 demo 启动 Tab 单搜索栏 + 启动项详情抽屉（v5）

## 背景
用户验收 v4 启动 Tab 时发现两个问题：
1. 启动 Tab 出现两个搜索栏（顶部大启动输入框 + 收藏下方小搜索栏），视觉冗余、易迷惑。
2. 启动 Tab 点击 app/url 收藏卡片会错误弹出文件夹抽屉（显示"项目资料"等文件夹内容）。

用户接受启动 Tab 也使用右侧滑栏，但要求滑栏内容必须是软件/网址的**路径、注释、添加日期**。

## 改动

### 1. 启动 Tab 只保留一个输入框
- 删除 `#launchSearch` 小搜索栏及其 DOM、事件绑定。
- 顶部大输入框 `#launch-input` 改为"搜索并启动软件/网址，回车启动…"：
  - `input` 事件：把值写入 `launchFilter`，驱动 `renderLaunch()` 实时过滤收藏/全部软件/全部网址卡片。
  - `keydown` Enter：按名称精确匹配 app/url，命中则启动/打开网址；未命中提示"未找到匹配项"。
- `#launch-toolbar` 仅保留「＋」和「管理」按钮，并 `justify-content:flex-end` 靠右，与顶部大输入框形成上下层次。

### 2. 启动项详情抽屉
- 新增 `openLaunchDrawer(type, item)`：
  - 抽屉标题 = 入口名称，副标题 = "软件/网址 · 分组"。
  - 抽屉主体显示：路径（`hero-path` 样式）、注释（`note`）、添加日期（`added`）。
  - 底部提供「启动」/「打开网址」按钮，点击才执行对应命令。
- 修改 `buildCard`：app/url 卡片主点击从"直接启动"改为"打开详情抽屉"。
- 抽屉状态新增 `drawerMode`（'folder' | 'launch'）与 `drawerItem`：
  - 返回按钮在 launch 模式下直接关闭抽屉。
  - `closeDrawer()` 清空 launch 状态，避免跨 Tab 混淆。

### 3. 数据层
- mock 数据 `DB.app` / `DB.url` 各条目补 `note` 与 `added` 字段，用于详情抽屉展示。

## 验证
- node 抽取 `<script>` 用 `new Function` 编译通过。
- grep 确认 `#launchSearch` 旧引用已清零、`openLaunchDrawer` 调用链路就位。
- 未做浏览器实渲，PM 双击 v5 验收。

## 局限
- 启动项详情抽屉目前为纯前端 mock；真实后端 `entries.json` 需同步补 `note`/`added` 字段才能落回真实项目。
- 启动 Tab 卡片单击改为两步操作（先出抽屉、再点启动），若 PM 希望保留一步启动，可在卡片上增加独立"详情"图标按钮，主点击保持直接启动。

## 待 PM 落回真实前端要点（F2 · 新功能）
- **落回位置**：`localhost/static/index.html`（抽屉 UI + 状态）+ `localhost/modules/core.py`（app/url 条目补 `note`/`added`）。
- **步骤**：
  1. 后端：`core.add_entry`/`update_entry` 对 app/url 类型接受并持久化 `note`、`added` 字段；`scan_entry`/加载时若缺省给空串/当天日期，避免 undefined。
  2. 前端：复用现有 `.drawer` 结构，新增 `drawerMode`（`'folder'`|`'launch'`）+ `drawerItem`；新增 `openLaunchDrawer(type,item)` 渲染路径（`.hero-path`）/注释（`note`）/添加日期（`added`），底部「启动/打开网址」按钮。
  3. 返回按钮在 launch 模式直接 `closeDrawer()`；`closeDrawer` 清空 launch 状态，避免跨 Tab 混淆。
- **验收**：点 app/url 卡「详情」滑出抽屉显示路径+注释+添加日期，按钮可启动；文件夹卡仍是进子目录行为，二者不串。
- **注意**：F2 与 F3 联动——详情抽屉由 F3 的「详情」按钮触发；若 PM 选择"主点击直接出抽屉"，则 F3 的「详情」按钮可省，但当前示范采用 F3（主点击一步启动 + 独立详情按钮）。
