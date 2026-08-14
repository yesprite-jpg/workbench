# agent.md — workbench（文件夹入口工作台）

> 给后续接手本项目的 agent / 协作者看的「项目说明书」。改本项目前先读完本文件，
> 尤其是「智能打开与 Obsidian URI 硬规则」和「已知坑」两节，避免重蹈覆辙。

---

## 1. 这是什么

`F:\workbench` 是一个**独立维护的本地工具项目**（已从 Obsidian vault 迁出，不再散落在知识库里）。

首个模块 **folder-launcher** 是一个「文件夹入口工作台」：把高频访问的本机文件夹 /
Obsidian 笔记收敛成**一屏直达的入口卡片墙**，解决「Obsidian 侧边栏层级太深、每次点很多下才到目标文件夹」的痛点。

- 每个入口 = 文件系统里的一个路径（文件夹或文件），由配置清单定义，不写死在代码里。
- 点入口卡片 → 库内笔记跳 Obsidian、库内文件夹 / 库外路径弹资源管理器。
- 实时版自带搜索框、深色模式、临时加路径、自动轮询刷新。

> ⚠️ 历史决策冲突提醒：`docs/adr/0001-*.md` 起草时只有 file:// 静态版，结论是「不常驻服务」。
> 后来用户明确要求加 **localhost 实时版**（`localhost/`），现已是主用方案，file:// 版降级为备份。
> 两版**并存、互不影响**，共用同一份 `entries.json`。

---

## 2. 目录结构

```
F:\workbench\
├── .venv/                        # 项目级虚拟环境（git 已忽略）：后续装组件只进这里，绝不污染全局 Python
├── agent.md                      # 本说明文件
├── CONTEXT.md                    # 术语表（入口/卡片墙/配置清单/生成器…），写文案前先对齐用词
├── localhost/                    # ★ 主用：实时版（常驻 Python 服务 + 页面内实时扫目录）
│   ├── serve.py                  # 核心服务：ThreadingHTTPServer，标准库零依赖；视图从 static/index.html 读取
│   ├── static/
│   │   └── index.html           # 前端视图（已从 serve.py 解耦为独立文件，单文件零外链，便于 UI 调整）
│   ├── entries.json              # ★ 单一真源配置（两版共用）
│   └── 启动.cmd                  # 双击拉起服务并自动开浏览器（%~dp0 自适应，复制到其他盘也能用）
├── backup_file_version/         # 备份：file:// 静态版（双击 launcher.html 即用，无需服务）
│   ├── launcher.html             # 烤好的单文件产物
│   ├── generate_launcher.py      # 生成器：读 entries.json → 扫目录 → 烤出 launcher.html
│   └── entries.json              # 配置快照（通常与 localhost 版一致，但不强制同步）
├── lessons/                      # 踩坑笔记（给 agent 看的复盘，不是给用户看的）
│   └── obsidian-uri-vault-not-found.md  # Obsidian URI 两次报错的硬规则，必读
└── docs/adr/
    └── 0001-local-static-html-over-online-or-server.md  # 早期架构决策（见上方冲突提醒）
```

---

## 3. 怎么跑起来

### 3.1 localhost 实时版（主用）
- 双击 `F:\workbench\localhost\启动.cmd` → 自动起服务 + 开浏览器 `http://localhost:8765/`。
- 关闭服务窗口或 Ctrl+C 即停止。**服务必须由本机用户双击启动**——agent 会话无法拉起常驻进程（见工作区 memory 的沙箱限制）。
- 手动起：`F:\workbench\.venv\Scripts\python.exe serve.py`（venv 由 WorkBuddy 托管的 3.13.12 创建，跑本项目脚本统一用它）。
- 行为：每次请求 `GET /api/entries` 都重新扫描目录 → 页面**实时**反映文件夹变化；前端每 4 秒静默轮询。

### 3.2 file:// 静态版（备份）
- 双击 `F:\workbench\backup_file_version\launcher.html` 即用。
- 改完 `entries.json` 后须重跑生成器刷新内容：`python generate_launcher.py`（在 `backup_file_version/` 目录内）。
- 运行时**零本机 IO**（清单在构建时写死）。

---

## 4. 配置（entries.json）

两版共用的单一真源在 `F:\workbench\localhost\entries.json`。结构：

```json
{
  "vault_root": "F:\\obsidianTemp\\maopao",   // Obsidian 库根；其下路径判定为「库内」
  "vault_name": "maopao",                      // vault 名称（仅作回退，真实链接用内部 ID）
  "entries": [
    { "name": "待办 raw/todo", "path": "F:\\obsidianTemp\\maopao\\raw\\todo", "group": "每日必看" },
    { "name": "收件箱 raw/inbox", "path": "F:\\obsidianTemp\\maopao\\raw\\inbox", "group": "每日必看" },
    { "name": "媒体库 mediaTemp", "path": "F:\\mediaTemp", "group": "外接目录" }
  ]
}
```

字段：
- `name`：卡片标题。
- `path`：绝对路径。库内相对 vault_root 的路径也会被 `os.path.abspath` 解析，但**建议直接写绝对路径**，避免歧义。
- `group`：卡片上的分组标签（可选）。

### 怎么加一个新入口（三种路径）
1. **固化进配置（推荐）**：编辑 `localhost/entries.json` 追加一条；刷新页面（实时版自动生效）/ 或重跑生成器（静态版）。
   页面里也能「粘贴路径 → 加临时入口 → 保存到配置」自动写回 entries.json。
2. **临时入口（仅本会话）**：页面粘贴路径 → 「加临时入口」，存在浏览器 localStorage + 服务端进程内白名单，**不落盘**，重启服务即消失。
3. **库外任意路径**（如 `F:\mediaTemp`）：直接写绝对路径即可，`make_link` 会判为库外走 `file://`。

---

## 5. ★ 智能打开与 Obsidian URI 硬规则（必读，否则必踩坑）

`make_link(abspath, vault_root, vault_id)` 的路由：
- **库内 `.md` 文件** → `obsidian://open?vault=<内部ID>&file=<相对路径>`（在 Obsidian 打开具体笔记）。
- **库内文件夹 / 库外任意** → `file://`（前端 JS 调 `/api/open`，由服务端 `subprocess.Popen(['explorer.exe', path])` 弹资源管理器）。

> 关键设计：库内**文件夹**也走 `file://` 弹资源管理器，**不**跳最近修改的笔记（旧版这么做过，被用户判定为语义错位）。

### Obsidian URI 三条硬规则（`lessons/obsidian-uri-vault-not-found.md` 详述）
1. `vault=` 用**内部 ID**（16 位 hash，从 `%APPDATA%\obsidian\obsidian.json` 的 `vaults` key 取），**不是文件夹名**。本机 maopao = `591434a8850cbbb0`。
2. 库内文件用 `file=` 传 **vault 内相对路径**，`.md` 后缀**必须省略**；**不要用 `path=` 传相对路径**（`path=` 只认绝对路径且会忽略 `vault`/`file`，错用就报 Vault not found）。
3. 路径里的 `/` 编码为 `%2F`（Python `urllib.parse.quote(rel, safe='')`）。

生成器用 `find_vault_id(vault_root)` 自动反查 ID，一般无需手填。改任何 `obsidian://` 链接逻辑前，**先读官方文档 + 对照 lessons 笔记**，不要凭记忆。

---

## 6. 安全模型（localhost 版）

浏览器 JS 不能拉起本机程序，所以「弹资源管理器」必须由服务端 Python 中介：

- `GET /api/open?path=<绝对路径>`：服务端 `subprocess.Popen(['explorer.exe', path])` 弹资源管理器。
  **白名单校验**：`path` 必须落在 `entries.json` 的入口路径之下（`Handler._is_under_any`）。否则 403。
- `POST /api/allow`：临时入口把自身路径注册进进程内 `ALLOWED_EXTRA` 集合（**不落盘、不污染 entries.json**），使其 `/api/open` 能放行。
- `GET /api/scan?path=<任意路径>`：无白名单，扫一次返回子项，专供临时入口拉真实文件列表。

> 外部网页因无 CORS 头被同源策略拦截，无法越权调用这些接口。所以放开临时入口的 /api/open 是可控的。
> **不要在 `_is_under_any` / `ALLOWED_EXTRA` 上做弱化**，否则等于允许任意网页拉起本机程序。

---

## 7. 关键文件速查

| 文件 | 角色 | 改它的时机 |
|------|------|-----------|
| `localhost/serve.py` | 实时版服务（HTTP 路由 + 扫目录 + 中介打开 + 读取 static/index.html） | 改打开逻辑 / 加接口 / 改后端 |
| `localhost/static/index.html` | 前端视图（HTML+CSS+JS 内联，单文件零外链） | 调 UI / 改样式 / 改前端交互 |
| `localhost/entries.json` | 配置单一真源 | 增删入口、换 vault |
| `backup_file_version/generate_launcher.py` | 静态版生成器 | 改链接逻辑（需与 serve.py 同步）后再重烤 |
| `lessons/obsidian-uri-vault-not-found.md` | Obsidian URI 踩坑复盘 | 新增坑时追加 |
| `CONTEXT.md` | 术语表 | 新概念定名时 |

> 静态版 `launcher.html` 是生成产物，**不要手改**，改 `generate_launcher.py` 后重跑生成。

---

## 8. 已知坑 / 给其他 agent 的提醒

1. **file:// + `target="_blank"` 被 Chrome/Edge 95+ 静默拦截** → 实时版已用 `/api/open` 服务端拉 explorer.exe 绕过；静态版仍受此限（库外子项点开可能无反应，这是静态版已知短板，不是 bug 待修）。
2. **库内文件夹误开笔记**：旧逻辑用 `most_recent_md` 代理，语义错位 → 已改为一律 `file://` 弹资源管理器。改 `make_link` 时不要退回旧逻辑。
3. **临时入口空白不可用**：历史 bug（card 短路渲染 + TMP 无 children + /api/open 403 三连）。当前实现靠 `POST /api/allow` + `GET /api/scan` + DOMContentLoaded 补扫解决，动前端时别破坏这条链路。
4. **迁移锁目录（已于 2026-08-14 清理）**：从 `F:\obsidianTemp\maopao\schema\folder-launcher` 迁到 `F:\workbench` 时，旧目录曾被运行中的旧服务窗口锁住。现已在用户授权后清理：config 仓 `git rm` + 提交 `2dc2e8d3`；删除前打了回滚 tag `folderlauncher-cleanup-backup-20260814`（`5ed119f9`，含迁移前最新 serve.py）。教训：删被占目录用 PowerShell 原生 `Remove-Item`，勿 `rm -rf` 锁中的目录；content 仓(.git-content)本就不跟踪该路径，无需处理。
5. **只追加、不覆盖**：用户明确要求 localhost 版与 file:// 版并存对比，不要为了「统一」删掉任一版。

---

## 9. 约定（非协商）

- 本项目所有文件只放 `F:\workbench\` 下，不散落知识库其他位置。
- 单文件零外链：HTML 全部 CSS/JS/图标内联，不引任何 CDN/框架；图标用内联 SVG，不用 emoji。
- 新增能力在 `F:\workbench\` 下开新子文件夹，别塞进 folder-launcher 现有目录。
- 依赖隔离：当前为 Python 标准库（http.server / json / os / pathlib / subprocess / urllib），**零第三方包**。若后续需要装组件（Flask / FastAPI / 前端构建链 / Pillow 等），**一律装进项目本地虚拟环境 `F:\workbench\.venv`**（已建好、git 已忽略），用 `F:\workbench\.venv\Scripts\pip install <pkg>`；**绝不装进全局 Python**，也别用 WorkBuddy 默认的隔离 venv。跑本项目脚本统一用 `F:\workbench\.venv\Scripts\python.exe`。
- 写操作（增删入口、改配置）属用户数据层面，动手前确认用户意图；本说明文档 `agent.md` / `CONTEXT.md` 可自由更新以反映项目现状。
