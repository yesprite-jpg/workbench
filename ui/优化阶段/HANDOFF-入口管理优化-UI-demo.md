# 工作台 · 入口管理优化（搜索 / 行内编辑 / 分组折叠）— UI Demo 改造指引

> 给 UI agent 的交接文档。目标：产出一份**可交互的暗色 HTML demo**，把三个新功能（搜索、行内编辑、分组折叠）的视觉与交互确定下来。真实后端由另一个 agent 接手，本 demo **只做前端视觉 + 假数据交互**，不接真实 API。

---

## 0. 背景与边界（务必先看）

这是本地启动页「个人工作台」（`F:\workbench`）。设计系统已锁定在 `F:\workbench\ui\mira2_v2.html`（暗色极简 / Linear·Vercel 取向）。

- ❌ **不要改** `F:\workbench\localhost\` 下的任何文件（那是真实应用，由另一个 agent 实现）。
- ✅ **新建**一个 demo 文件：`F:\workbench\ui\workbench-入口管理优化-demo.html`。
- ✅ 视觉严格照 `mira2_v2` 铁律：纯黑底 `#000`、hairline `#333`、单一蓝强调 `#4285f4`、圆角 `2px`、系统无衬线字体栈、**line 风格图标、近无投影无渐变**。
- ✅ demo 用假数据即可（JS 数组），但**数据结构必须和下方「数据契约」一致**，否则另一个 agent 无法 1:1 对接。
- ✅ 现有真实应用**已有**这些模式，demo 请**扩展而非重造**：卡片 `.card`、hover 出现的删除按钮 `.card-del`、收藏星标、添加弹窗（含「分组」字段）、单个「全部入口」折叠。你的新增是**搜索、行内编辑、分组折叠**三块。

---

## 1. 你要新建 / 参考的文件

| 动作 | 文件 | 说明 |
|---|---|---|
| **新建** | `F:\workbench\ui\workbench-入口管理优化-demo.html` | 交付物本体。复制 `mira2_v2.html` 的 `<style>` 令牌块起手，再叠加本指引的功能。 |
| 参考（只读） | `F:\workbench\ui\mira2_v2.html` | 设计令牌与组件样式基准（卡片、抽屉、模态、折叠）。 |
| 参考（只读） | `F:\workbench\localhost\static\index.html` | 真实应用的现有 DOM 结构（`renderCards` / `.card` / `.card-del` / 添加弹窗 / 折叠），demo 的 class 命名尽量与之对齐，降低对接成本。 |
| 参考（只读） | `F:\workbench\ui\mira2_v2_UI交付文档.md` | 视觉验收标尺（如看细节）。 |

> demo 允许用 CDN lucide / fontawesome 画图标（原型无妨），但**请记下你用了哪些 icon 名字**（见第 6 节输出清单），真实实现会换成内联 SVG。

---

## 2. 数据契约（demo 的假数据必须长这样）

三类入口，统一字段；`fav` 决定进「常用」还是「全部入口」。

```js
// 文件夹（无 type 字段，按 path 定位）
const FOLDER = [
  { name: '分镜课笔记', path: 'F:\\workbench\\lessons', group: '课程', fav: true,  count: 4, link: '…' },
  { name: '备份vault',  path: 'F:\\obsidianTemp\\backup', group: '工具', fav: false, count: 200, link: '…' },
  { name: '截图归档',   path: 'F:\\mediaTemp',            group: '',     fav: false, count: 58,  link: '…' }, // 空 group → 归入「未分组」
];

// 软件 / 网址（有 type，按 target 定位）
const APP = [
  { name: 'VS Code', target: 'code',        group: '开发', fav: true,  desc: '代码编辑器' },
  { name: 'OBS',     target: 'obs64',       group: '工具', fav: false, desc: '录屏' },
];
const URL = [
  { name: 'GitHub',  target: 'https://github.com', group: '开发', fav: true,  desc: 'github.com' },
  { name: '即刻',    target: 'https://okjike.com',  group: '',     fav: false, desc: 'okjike.com' },
];
```

- `group` 为空字符串 `''` 的，渲染时归入 **「未分组」** 一组。
- 「常用」区只渲染 `fav === true` 的项；「全部入口」区渲染其余项（已 fav 的不必重复出现，按现有真实应用逻辑）。

---

## 3. DOM 契约（关键！决定对接零误差）

为了让另一个 agent 把 demo 直接换成真实数据，**请严格使用以下 class / data 属性**：

### 3.1 卡片（三类通用）
```html
<div class="card" data-type="folder|app|url" data-key="<path或target>" data-name="<name>">
  <span class="star on" data-star>★svg</span>          <!-- 收藏，沿用现有 -->
  <span class="card-edit" data-edit title="编辑入口">✎svg</span>   <!-- 新增：铅笔，hover 出现 -->
  <span class="card-del" data-del title="删除入口">✕svg</span>     <!-- 沿用现有 -->
  <div class="c-name">分镜课笔记</div>
  <div class="c-meta">课程 · 4 项</div>
</div>
```
- `.card-edit` 的显隐规则**完全照 `.card-del`**：默认 `opacity:0`，`.card:hover .card-edit{opacity:1}`。
- `data-key` = 该条目的定位键（folder 用 path，app/url 用 target），编辑/删除时回传给后端。

### 3.2 分组折叠（「全部入口」区内）
```html
<div class="group" data-group="课程">
  <div class="group-head" data-group-toggle>
    <span class="group-caret">▾</span>
    <span class="group-name">课程</span>
    <span class="group-count">3</span>
  </div>
  <div class="group-body">
    <!-- 该组下的 .card 列表 -->
  </div>
</div>
```
- 点击 `.group-head` 切换 `.group-body` 的显隐（caret 旋转 90°）。
- 空 group 用 `data-group="未分组"` 渲染。
- 搜索激活时，**只显示含命中卡片的 group**，空组隐藏。

### 3.3 搜索框
```html
<input id="entrySearch" class="entry-search" placeholder="搜索入口名称…" />
```
- 放在「全部入口」标题区上方（参考 Launch 页已有的 `.launch-search` 样式，但字号小一号，作为列表内过滤器）。
- 输入即过滤：遍历当前 Tab 下所有 `[data-type]` 卡片，按 `data-name` 包含匹配显隐；**纯客户端，不触盘**。

### 3.4 编辑弹窗（新增，复用现有添加弹窗样式）
沿用真实应用添加弹窗的 `.modal` / `.modal-label` / `.modal-input` 结构，字段改为：
```html
<form id="edit-form" data-type="folder" data-key="<原key>">
  <label class="modal-label">名称</label>
  <input class="modal-input" id="edit-name" />
  <label class="modal-label">路径 / 地址</label>   <!-- folder 显示“路径”，app/url 显示“地址” -->
  <input class="modal-input" id="edit-key" />
  <label class="modal-label">分组（可选）</label>
  <input class="modal-input" id="edit-group" placeholder="如：工具 / 课程 / 开发" />
  <button type="submit" class="modal-btn">保存</button>
</form>
```
- 打开时**用所点卡片的现有值预填**三个字段。
- 保存时：demo 内 `mockUpdate()` 修改本地数组 → **重新从数组渲染整个列表**（这就是要演示的「改完即重渲染」模式，见第 5 节 bug 规避）。

---

## 4. 三个功能的交互规格

### A. 搜索（纯客户端过滤）
- 触发：在 `#entrySearch` 输入，实时过滤当前 Tab 的「全部入口」卡片（`data-name` 包含匹配，大小写不敏感）。
- 联动分组折叠：搜索时隐藏无命中卡片的 group；清空搜索恢复全部分组显隐状态。
- 不触盘、不发请求。

### B. 行内编辑（铅笔 → 预填弹窗）
- 卡片 hover 显示铅笔 `.card-edit`；点击 → 打开编辑弹窗，三个字段预填该卡片当前值。
- 提交 → `mockUpdate()` 改本地数组 → 关闭弹窗 → **重渲染列表**（含「常用」与「全部入口」两区）。
- demo 无需真写盘；用 `console.log('update', payload)` 示意即可。

### C. 分组折叠（每组独立收起）
- 「全部入口」区改为按 `group` 分块；每块有可点的组头（名称 + 数量 + caret）。
- 点击组头只收起/展开**该组**，不影响其他组。
- 空 group → 「未分组」组。

---

## 5. 给 UI agent 的「为什么」（避免重蹈覆辙）

上一版后端被回滚的根因是**数据流错误**：写盘后前端没重新拉列表、拿着旧内存当真相。所以本 demo 要**演示正确模式**：
> 编辑保存后，**必须从数据源（demo 里的 JS 数组）重新渲染整块列表**，而不是只 patch 那一张 DOM。

demo 只要做好这件事的视觉与交互示范，另一个 agent 接真实 API 时就能照葫芦画瓢（写盘成功 → 重新 `fetch` 列表 → 重渲染），从根上避开旧 bug。

---

## 6. 需要你输出给我的东西（清单）

请把以下三项回传给我（另一个 agent），缺一项我无法零误差对接：

1. **demo 文件**：`F:\workbench\ui\workbench-入口管理优化-demo.html`（可交互、暗色、可直接双击打开）。
2. **交互规格短文**（200 字内，或直接在文件顶部注释写清）：
   - 搜索框**放在哪**、过滤哪些区；
   - 编辑弹窗的**字段清单与标签**（名称/路径或地址/分组）；
   - 分组头的** markup 与折叠行为**；
   - 你**实际用到的 icon 名字列表**（如 `pencil`、`star`、`x`、`chevron-down`），方便我换成内联 SVG。
3. **确认**：demo 假数据已按第 2 节「数据契约」的三类结构（含空 group→未分组、fav 分流）。

可选：一张浏览器截图（若方便），用于我核对视觉细节。

---

## 7. 我（另一个 agent）会实现的真实后端契约（供你对齐 demo 行为）

- 编辑提交：`POST /api/<type>/update`，JSON `{ oldKey, name, key, group }` → 返回 `{ ok: true }`。
- 前端在收到 `ok` 后**重新拉取该 type 的列表并重渲染**（不是局部 patch）。
- 搜索 / 分组折叠 **纯前端**，不调用后端。
- 删除沿用现有 `POST /api/<type>/delete`（已存在）。

> 即：你的 `mockUpdate()` 在真实版里就是「POST update + 重拉列表」。行为一致即可。
