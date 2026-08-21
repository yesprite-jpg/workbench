# 个人工作台（解耦版 / decouple）

一个**纯本地、零构建**的个人工作台 Web 应用：文件夹入口、应用/URL 启动盘、待办清单、笔记四个 Tab 开箱即用。

- 后端：Python 标准库（`http.server`），**零第三方依赖**，无需 `pip install`
- 前端：单个静态 `index.html`，无打包、无框架、无 CDN
- 架构：**hub-and-spoke** —— 每个 Tab 后端是一个独立模块，前端用注册表 `REGISTRY` 驱动，增删 Tab 不碰旧代码

> 本仓库默认分支为 `decouple`（解耦版）。`localhost/` 目录即完整可运行的服务；根目录下其余文档（`DESIGN.zh.md`、`ui/`、`lessons/` 等）是整体设计资料与示范原型，非运行必需。`backup_file_version/` 是一个独立小工具的样例数据，与 `localhost` 服务无关。

---

## 快速开始

```bash
# 1. 克隆（默认分支 decouple）
git clone https://github.com/yesprite-jpg/workbench.git
cd workbench

# 2. 进入服务目录
cd localhost

# 3. 启动（需本机已安装 Python 3，且加入 PATH）
python serve.py
# 或 Windows 双击 localhost/启动.cmd

# 4. 浏览器打开
#    http://localhost:8765
```

首次启动会自动创建数据目录与空数据文件，直接可用。

### 关于「启动.cmd」（Windows）

`localhost/启动.cmd` 是隔离启动器，会**强制占用 8766 端口**并把数据隔离到 `localhost/decouple_data/`：

```bat
set WB_PORT=8766
set WB_DATA_DIR=%~dp0decouple_data
python serve.py
```

适用于本机已有一个旧版（8765）在跑、想并行试用解耦版的场景。直接 `python serve.py` 则使用默认 8765 与默认数据目录。

---

## 环境变量

| 变量 | 默认值 | 作用 |
|---|---|---|
| `WB_PORT` | `8765` | 服务监听端口，用于端口隔离 |
| `WB_DATA_DIR` | `localhost/`（服务所在目录） | 运行数据（entries/todo/notes 等 json）存放目录 |

例：把数据放到独立目录、换端口

```bash
WB_PORT=9000 WB_DATA_DIR=/data/workbench python serve.py
```

---

## 目录结构

```
workbench/
├── localhost/                 # 工作台服务（可运行部分）
│   ├── serve.py               # 入口：仅合并路由 + 静态托管，无业务路由
│   ├── 启动.cmd               # Windows 隔离启动器（强制 8766 + 独立数据）
│   ├── static/
│   │   └── index.html         # 前端：REGISTRY 注册表 + 通用渲染器 + 各 Tab 渲染
│   └── modules/               # 后端：每个 Tab 一个独立模块（hub-and-spoke）
│       ├── core.py            # 共享内核：配置读写、目录自愈、端口/数据开关
│       ├── __init__.py        # 模块注册中心（from . import ... + MODULES 列表）
│       ├── folder_entry.py    # Tab: 文件夹
│       ├── app_launch.py      # Tab: 启动(app 部分)
│       ├── url_entry.py       # Tab: 启动(url 部分，与 app 合并为同一 Tab)
│       ├── todo.py            # Tab: 待办
│       ├── notes.py           # Tab: 笔记（新增 Tab 的隔离范本）
│       └── backup.py          # 非 Tab 模块：仅贡献备份/导入导出路由
└── docs/                      # 项目文档（台账、对照、接手铁律等，见下文）
```

---

## 内置 Tab

| Tab | id | 后端模块 | 存储 |
|---|---|---|---|
| 文件夹 | `folder` | `folder_entry.py` | `entries.json` |
| 启动 | `launch` | `app_launch.py` + `url_entry.py`（合并） | `entries.json` |
| 待办 | `todo` | `todo.py` | `todo.json` |
| 笔记 | `notes` | `notes.py` | `notes.json` |

---

## 架构要点：两个「单一真相源」

解耦版把"Tab 是否存在"收敛成**两个注册点**，导航/显隐/挂载全部动态派生，不再写死：

1. **后端真相源** —— `modules/__init__.py` 的 `MODULES` 列表
2. **前端真相源** —— `static/index.html` 的 `const REGISTRY = { ... }`

`serve.py` 不写任何业务路由，只调用 `get_routes()` / `get_tabs()` 合并各模块；前端 `renderNav()`、`switchTab()`、`refreshAll()` 全部按这两个注册表遍历，因此**增删 Tab 无需改动控制流**。

---

## 开发指引：加一个 Tab

以已落地的 `notes`（笔记）为范本。**加 Tab = 丢一个模块文件 + 两处各注册一行，旧 Tab 零改动。**

### 1. 新建后端模块 `modules/xxx.py`

导出三个契约对象：`NAME`、`TAB`、`routes()`。

```python
# modules/xxx.py
import os, json
from . import core

NAME = "xxx"

TAB = {
    "id": "xxx",                 # 唯一标识，前端 REGISTRY 的 key
    "label": "我的Tab",           # 导航显示名
    "icon": "box",               # 图标名（见 index.html 的 ICON 表）
    "kind": "custom",            # 'entries' | 'todo' | 'custom'
    "storage": "xxx",            # 数据文件名（不含 .json），自管不污染共享数据
    "mergeFrom": None,           # 组合型 Tab 用（如 launch 合并 app+url），普通 Tab 用 None
    "fields": [                  # 添加表单字段（驱动通用弹窗）
        {"key": "title", "label": "标题", "type": "text"},
    ],
}

# 自管存储：复用 core.DATA_DIR 以尊重 WB_DATA_DIR 隔离开关
XXX_PATH = os.path.join(core.DATA_DIR, "xxx.json")

def load():
    try:
        with open(XXX_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []                # 容错：文件缺失/损坏返回空，不崩

def save(data):
    os.makedirs(core.DATA_DIR, exist_ok=True)   # 双保险：目录缺失自愈
    tmp = XXX_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, XXX_PATH)

def routes():
    return {
        "/api/xxx":        lambda ctx: core.json_resp(load()),
        "/api/xxx/add":    lambda ctx: ...,   # 处理 POST，写后 save()
    }
```

> `kind` 选择：`entries` 类（卡片列表 + 搜索 + 通用添加弹窗）可直接用前端 `genericRender()`；`todo` 类走待办渲染；`custom` 需自己写渲染器（参考 `notes` 的 `<tab-notes>` Web Component，自带错误边界硬隔离）。

### 2. 后端注册：`modules/__init__.py` 加一行

```python
from . import folder_entry, app_launch, url_entry, todo, backup, notes, xxx

MODULES = [folder_entry, app_launch, url_entry, todo, notes, xxx]
```

### 3. 前端注册：`static/index.html` 的 `REGISTRY` 加一项

```javascript
const REGISTRY = {
  folder: { kind:'entries', render: renderFolder },
  launch: { kind:'custom', mergeFrom:['app','url'], render: renderLaunch },
  todo:   { kind:'todo',   render: renderTodo },
  notes:  { kind:'custom', mergeFrom:null, render: mountTabNotes },
  xxx:    { kind:'entries', render: genericRender },   // ← 加这一行即可
};
```

`kind:'entries'` 的 Tab 用 `genericRender()` 时**无需写前端渲染函数**，通用组件自动处理列表/搜索/添加。其余旧 Tab 的 `renderFolder` / `renderLaunch` / `renderTodo` **一行都不用动**。

---

## 开发指引：删除一个 Tab

1. `modules/__init__.py`：从 `MODULES` 列表去掉该模块（及其 `from . import`）
2. `static/index.html`：`REGISTRY` 中删掉对应那一项

导航、显隐、挂载会自动跟随消失；其路由在 `get_routes()` 合并时一并移除。无需改动 `switchTab` / `renderNav` / `refreshAll`。

> 旧版（单体架构）删除 Tab 要同步改写死的 tab 数组、静态面板、渲染函数，漏一处即崩溃；解耦版因"单一真相源"不存在此问题。详见 `docs/decouple-8766-vs-old.md`。

---

## 数据文件与安全

- 运行数据（`entries.json` / `todo.json` / `notes.json` / `decouple_data/`）**绝不进 git**，已在 `.gitignore` 排除。
- 验证用的临时数据须清理回空态再交付。
- 项目记忆（`.workbuddy/`）与浏览器调试 profile（`.tmp_shots/profile*/`）同样不入库。

---

## 给接手 / 协作者的文档

| 文档 | 内容 |
|---|---|
| `docs/AGENT-CONTRACT.md` | **接手铁律**：隔离/端口地图/改动工作流/运行数据安全/Git 纪律/审计约束，长期维护必读 |
| `docs/STATUS.md` | 进度台账（Task 索引 + 当前状态 + 下一步），每次实质改动同步更新 |
| `docs/decouple-8766-vs-old.md` | 解耦版 vs 旧版差异 + 改/加/删 Tab 工作流对比 |
| `docs/decouple-plan.md` | 解耦实施计划与决策记录（ADR） |

---

## 运行要求

- Python 3（标准库即可，**无需安装任何依赖**）
- 现代浏览器（服务本地访问，无需联网）
- 操作系统：Windows / macOS / Linux 均支持（`启动.cmd` 仅 Windows 用，其它平台用 `python serve.py`）

---

## License

个人项目，仅供学习与自用。
