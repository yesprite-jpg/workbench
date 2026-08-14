# ADR 0002 — 采用「中台 + 模块（hub-and-spoke）」架构

- 状态：已采纳（2026-08-14，PM 定稿）
- 决策人：PM（WorkBuddy）经与用户逐题确认

## 背景

`F:\workbench` 原为单文件 `serve.py`（folder-launcher），内含 ~250 行内联 HTML + 全部业务逻辑。用户明确：本项目将**长期加功能**，且希望「一个功能一个代码文件、由一个中台连接」，即尽量解耦。后续 v1 要新增软件启动、网址入口、待办三个组件，若继续堆在单文件里，改动面会互相污染。

## 决策

采用 **hub-and-spoke（中台 + 模块）**：

- `server.py` 只做 HTTP 服务与路由分发，**不含业务逻辑**。
- 每个功能 = `localhost/modules/xxx.py`，遵守统一接口契约（导出 `NAME` / `TAB` / `routes()`）。
- 模块在 `modules/__init__.py` **显式注册**（不引 `importlib` 自动扫描，小项目显式 > 魔法）。
- 前端 `GET /api/manifest` 拿全部 Tab 元数据动态渲染；**加模块自动多一个 Tab，`server.py` 不动**。

**不引入** Flask / FastAPI / 前端构建链等 Web 框架。解耦靠「文件边界 + 统一接口」，不靠框架。

## 理由

- 用户要「长期加功能 + 尽量解耦」两者兼得，hub-and-spoke 是唯一同时满足的路。
- 零依赖、单 HTML 前端已满足需求，上框架是过度设计（YAGNI）。
- URI 那些坑（make_link / find_vault_id / obsidian://）锁在 `folder_entry.py`，改打开逻辑不会误伤别的模块。
- 与用户已选的「顶部 Tab 分视图」天然咬合：一个模块 = 一个 Tab。

## 取舍 / 代价

- 每个模块需守统一接口，有一点样板代码（`NAME`/`TAB`/`routes()`）。
- 不用自动发现，新增模块必须手动在 `__init__` 注册（可接受的小代价，换来可预测性）。

## 影响

- `serve.py` 拆为 `server.py` + `modules/{folder_entry,app_launch,url_entry,todo}.py` + `modules/__init__.py`。
- `static/index.html` 改为动态渲染 Tab（读 `/api/manifest`）。
- `entries.json` 入口增加 `type` 字段（path/app/url）。
- 详见 `docs/PRD-v1.md`。
