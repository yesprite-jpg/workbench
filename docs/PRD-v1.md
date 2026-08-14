# PRD — 个人工作台（Workbench）v1

> 文档角色：由 PM（WorkBuddy）定范围与组件。设计 Agent 据此出 UI 原型；开发待用户拍板后启动。
> 版本：v1.0　状态：需求已闭合，设计已交付，待开发拍板　日期：2026-08-14（v1.0）/ 2026-08-15（风格反转至暗色）
> 本文件是 v1 的权威范围定义；术语以 `CONTEXT.md` 为准，架构决策见 `docs/adr/0002-*.md` 与 `0003-*.md`。

---

## 1. 产品定位与目标

一个**纯本地、零账号、零云**的个人启动控制台。把你本机的高频操作收敛成一屏「240 侧边栏 + 主区三 Tab（文件夹 / 启动 / 待办）+ 默认展开的项目资料抽屉」：

- 开文件夹 / 笔记（`folder_entry`）
- 拉起软件（`app_launch`）
- 开网址（`url_entry`）
- 管待办（`todo`）

它把原本散落在 Obsidian 侧边栏、资源管理器、开始菜单、浏览器书签里的动作，统一成一个入口墙。本工作台由首个模块 folder-launcher 演进而来，继续保留 localhost 实时版与 file:// 静态版并存。

## 2. 设计原则（非协商）

- **零第三方依赖**：纯 Python 标准库 + 单 HTML 前端（CSS/JS 内联），不引 Flask/FastAPI/前端构建链。
- **中台 + 模块（hub-and-spoke）**：`server.py` 只做 HTTP 路由分发，不写业务；每个功能 = `modules/xxx.py` 显式注册。
- **配置即数据**：入口存 `entries.json`（带 `type`），待办存独立 `todo.json`，均不写死在代码里。
- **安全硬边界**：动作类入口（app / url）必须来自配置清单，**禁止任意外部输入拼 exe 路径或 URL 触发**。
- **一个模块 = 一个 Tab（或共享 Tab）**：UI 组织与代码组织一一对应；`app_launch` 与 `url_entry` 共享「启动」Tab。
- **UI 风格**：暗色极简（Linear/Vercel 取向），视觉铁律见 §7 与 `docs/design-agent-brief.md`；还原基准为 `ui/mira2_v2_UI交付文档.md` + `ui/mira2_v2.html`。

## 3. v1 组件清单与范围

| 组件 | 入口类型 | 一句话 | 状态 |
|---|---|---|---|
| 文件夹入口 `folder_entry` | `path` | 开本机文件夹 / Obsidian 笔记；点卡开项目资料抽屉 | 已有逻辑，待重构迁入模块 |
| 软件快速启动 `app_launch` | `app` | 白名单内一键拉起 exe/lnk/cmd | v1 新建 |
| 网址入口 `url_entry` | `url` | 一键开网页（课程/直播/GitHub） | v1 新建 |
| 待办 `todo` | — | 独立待办列表（勾选/截止日/分组/拖拽排序） | v1 新建 |
| 中台路由 + Tab 框架 | — | 合并模块路由 + 动态渲染 Tab + 侧栏 + 抽屉壳 | v1 新建（架构地基） |

> 注：**「启动」Tab 合并 `app_launch` + `url_entry` 两个模块**（一个 Tab 内分「常用软件 / 常用网址」两区块），与 `mira2_v2` 设计一致；其余模块各占一个 Tab。另含**项目资料抽屉**（详情面板）：点文件夹入口卡 → 右侧 420px 抽屉默认展开，展示该文件夹文件列表，归属 `folder_entry` 模块。

## 4. 组件规格

### 4.1 文件夹入口 `folder_entry`
- 入口类型 `type=path`；字段 `name` / `path` / `group`。
- **智能打开**：库内 `.md` → `obsidian://`（内部 ID + `file=` + 去 `.md` + `%2F`）；库内文件夹 / 库外 → `file://`（服务端 `explorer.exe` 中介 + 白名单校验）。
- 实时扫目录：前端每 4s 轮询 `/api/folder/list`，服务端每次请求重扫。
- v1 由现有 `serve.py` 的扫描/open/make_link/find_vault_id 逻辑迁移而来（URI 坑全部锁在该模块内）。
- **项目资料抽屉（详情面板）**：点入口卡 → 右侧 420px 抽屉默认展开，展示该文件夹的文件列表（icon+名称+修改时间）。抽屉头部含「← 文件夹」返回胶囊与极简 ✕ 关闭。归属本模块，数据由服务端实时扫描目标路径返回。

### 4.2 软件快速启动 `app_launch`
- 入口类型 `type=app`；字段 `name` / `target`（exe/lnk/cmd 绝对路径）/ `group`。
- 点击 → 服务端 `subprocess` 拉起。**必须白名单**：仅 `entries.json` 声明项可拉，禁止前端自由传路径。
- **v1 不做命令/脚本（带参数的进阶形态）**。

### 4.3 网址入口 `url_entry`
- 入口类型 `type=url`；字段 `name` / `target`（URL）/ `group`。
- 点击 → 默认浏览器拉起（或指定浏览器）。同样必须来自配置清单。
- 本质就是带 `type` 的入口，成本最低。

### 4.4 待办 `todo`
- **独立存储 `todo.json`**，不与任何 Obsidian vault 耦合（v1 完全解耦，桥接 Obsidian 留作后续）。
- 字段（v1）：`id` / `title` / `done`(bool) / `due`(date|null) / `group`(string|null)。
- 操作：增 / 删 / 改（标题、完成状态、截止日、分组）/ 列；前端 Tab 内渲染列表 + 勾选 + 拖拽排序（顺序即优先级）。
- **v1 不做优先级 / 备注字段**（YAGNI，数据留扩展位）。

## 5. 架构：中台 + 模块（hub-and-spoke）

```
localhost/
├── server.py            # 中台/hub：HTTP 服务 + 合并路由 + /api/manifest
├── modules/
│   ├── __init__.py      # 显式注册启用的模块（小项目：显式 > 自动发现）
│   ├── folder_entry.py  # 路径入口 + 项目资料抽屉
│   ├── app_launch.py    # 软件启动（白名单拉 exe）
│   ├── url_entry.py     # 网址入口
│   └── todo.py          # 待办 CRUD
├── static/index.html    # 前端：侧栏 + 三 Tab + 抽屉壳（暗色，按 mira2_v2 还原）
└── entries.json         # 配置（入口带 type）
```

**统一接口契约**（每个模块遵守）：

```python
NAME = "folder_entry"
TAB  = {"id": "folder", "label": "文件夹", "icon": "folder"}  # 给前端的 Tab 元数据
def routes():  # 返回该模块路由表 {"/api/folder/list": handler, ...}
```

中台合并所有模块的 `routes()` 成一张路由表；前端 `GET /api/manifest` 拿到全部 Tab 元数据动态渲染。**加模块 = 新建 `modules/xxx.py` + 在 `__init__` 注册，`server.py` 一行不用动。**

> **Tab 映射（关键）**：`folder_entry`→「文件夹」、`app_launch` 与 `url_entry` 共享同一 `TAB.id="launch"`→「启动」(一个 Tab 内两区块)、`todo`→「待办」。即两个模块可共用一个 Tab id 在前端聚合渲染。

## 6. 数据模型

### entries.json（扩展，带 type）
```json
{
  "vault_root": "F:\\obsidianTemp\\maopao",
  "vault_name": "maopao",
  "entries": [
    {"type":"path","name":"待办 raw/todo","path":"F:\\obsidianTemp\\maopao\\raw\\todo","group":"每日必看"},
    {"type":"app","name":"mpv","target":"F:\\player\\mpv.exe","group":"工具"},
    {"type":"url","name":"B站直播","target":"https://live.bilibili.com","group":"课程"}
  ]
}
```

### todo.json
```json
[
  {"id":"u1","title":"交分镜课作业","done":false,"due":"2026-08-20","group":"每日必看"}
]
```

## 7. UI 规范（硬约束，v1 已定稿）

> 视觉基线：**`F:\workbench\ui\mira2_v2.html`** + **`F:\workbench\ui\mira2_v2_UI交付文档.md`**（设计 Agent 已交付，作为还原与验收标尺）。以下为其提炼的设计铁律。

- **布局**：240px 固定侧边栏（导航 文件夹/启动/待办 + 底部速记框 + 主题切换）+ 主区三 Tab（文件夹 / 启动 / 待办）+ 右侧 420px 项目资料抽屉（默认展开）。主区 padding 48/56，抽屉打开时 padding-right 让位至 476。
- **风格铁律**：纯黑底、hairline 分隔、近直角（2px 圆角）、单一蓝强调、**无投影、无渐变、无拟物**。导航选中态 = 左侧 1px 竖线 + 文字变白（非背景填充/药丸）。
- **深色（主）Token**：底 `#000000`、表面 `#0a0a0a`、文字 `#ffffff`、次要 `#666666`、hairline `#333333`（hover `#555555`）、强调蓝 `#4285f4`、圆角 `2px`。
- **浅色（副，可切换）Token**：底 `#ffffff`、表面 `#fafafa`、文字 `#000000`、次要 `#999999`、hairline `#e0e0e0`、强调蓝 `#1967d2`。
- **字体**：系统无衬线栈 `-apple-system, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif`（中文优先 PingFang/雅黑），**不用 Inter**。
- **图标**：line 风格，**内联 SVG**；原型用 lucide/fontawesome CDN，**开发必须改为内联 SVG，禁用任何 CDN**。
- **收藏上限（刻意为之，勿统一）**：文件夹常用 **8** 个、软件/网址常用各 **5** 个；超出弹提示。
- 详细逐元素尺寸、交互规则 F1–F12、验收清单 A–G 见交付文档 §3–§7。

## 8. 安全模型

- 动作入口（app/url）一律走服务端中介；`/api/open` 与 `/api/launch` 均须校验 `target` 来自 `entries.json` 白名单，不允许前端自由传路径/exe/URL。
- 临时入口（粘贴路径本会话临时加）保持与现有 localhost 版一致：进程内注册、不落盘、不污染配置。

## 9. 不在范围（backlog，本版不做）

- 统一搜索（跨组件过滤）
- 知识库数据分析（结构健康 / 产出指标）
- 最近文件（自动列关键目录最近 N 个）
- 命令 / 脚本入口（带参数）
- 多场景配置档（工作 / 学习）
- Ctrl+K 命令面板
- 桥接 Obsidian `raw/todo` 双向同步

## 10. 交付里程碑（建议顺序，待用户许可后开工）

- **M0 架构地基**：`server.py` 中台 + `modules` 注册骨架 + `/api/manifest` + 前端侧栏/Tab/抽屉壳（按 mira2_v2 暗色还原）。
- **M1** `folder_entry` 模块（迁移现有逻辑 + 项目资料抽屉）。
- **M2** `app_launch` 模块（白名单拉 exe）。
- **M3** `url_entry` 模块。
- **M4** `todo` 模块 + `todo.json` + CRUD 接口。
- （设计已完成：UI 原型 `ui/mira2_v2.html` + 交付文档 `ui/mira2_v2_UI交付文档.md`，开发按此还原。）

## 11. 决策记录（ADR）

- **ADR 0002**：采用「中台 + 模块（hub-and-spoke）」架构，不引入 Flask/FastAPI 等 Web 框架。理由：零依赖、单 HTML 前端已满足需求；解耦靠文件边界 + 统一接口，不靠框架；未来加功能 = 丢一个模块文件。
- **ADR 0003**：v1 视觉风格由早期锁定的「瑞士白底极简」**反转为「暗色极简」**（纯黑 #000000 / 强调蓝 #4285f4 / 系统字体 / 2px 圆角），基线定为 `ui/mira2_v2.html` + 交付文档。理由：用户审完设计稿后明确采用该暗色方向，推翻 PRD 起草期的 Swiss 假设；决策难逆转，故立 ADR。所有涉及风格的文件（MEMORY.md 风格约定、本 PRD §7、design-agent-brief §4）已反向更新。
- 用户红线：**未许可前不写代码**；设计先行，开发待用户拍板。
