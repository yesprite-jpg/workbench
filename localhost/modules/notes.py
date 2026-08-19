# -*- coding: utf-8 -*-
"""笔记模块（notes）—— 隔离型新 Tab 范本（phase ③ 验证"轻量添加"）。

设计目标（对照解耦决策 D1/D4/D5）：
- 独立存储 notes.json，自管 load/save；复用 core.DATA_DIR 以尊重 WB_DATA_DIR 隔离开关
  （core.py 零改动，证明"加 tab 不必动内核"）。
- 前端自包含 renderer：<tab-notes> Web Component + 错误边界（硬隔离，
  单个 Tab 的渲染/交互异常被圈在自身 DOM 内，不扩散到其它 Tab）。
- 证明"加 tab = 丢此模块 + 在 REGISTRY 注册一项"，旧 tab（folder/app/url/todo/launch）代码零改动。

路由：
- GET  /api/notes        : 列表
- POST /api/notes/add    : 新增 {title, content}
- POST /api/notes/update : 改 {id, title?|content?}
- POST /api/notes/delete : 删 {id}
"""
import os
import json
from . import core

NAME = "notes"
TAB = {
    "id": "notes", "label": "笔记", "icon": "note",
    "kind": "custom", "storage": "notes", "mergeFrom": None,
    "fields": [
        {"key": "title", "label": "标题", "type": "text"},
        {"key": "content", "label": "内容", "type": "textarea"},
    ],
}

# 独立存储：notes 不污染共享 entries.json，也不依赖其它 tab 的数据文件。
NOTES_PATH = os.path.join(core.DATA_DIR, "notes.json")


def load_notes():
    try:
        with open(NOTES_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return []


def save_notes(data):
    os.makedirs(core.DATA_DIR, exist_ok=True)  # 双保险：目录缺失时自愈
    tmp = NOTES_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, NOTES_PATH)


def _next_id(items):
    n = 0
    for it in items:
        if isinstance(it.get("id"), str) and it["id"].startswith("n"):
            try:
                n = max(n, int(it["id"][1:]))
            except ValueError:
                pass
    return "n%d" % (n + 1)


def handle_list(ctx):
    ctx.ok({"items": load_notes()})


def handle_add(ctx):
    b = ctx.body or {}
    title = (b.get("title") or "").strip()
    if not title:
        return ctx.err(400, "title 必填")
    items = load_notes()
    item = {"id": _next_id(items), "title": title, "content": (b.get("content") or "").strip()}
    items.append(item)
    save_notes(items)
    ctx.ok({"item": item})


def handle_update(ctx):
    b = ctx.body or {}
    iid = b.get("id", "")
    items = load_notes()
    for it in items:
        if it["id"] == iid:
            for k in ("title", "content"):
                if k in b:
                    it[k] = b[k]
            save_notes(items)
            return ctx.ok({"item": it})
    ctx.err(404, "未找到该笔记")


def handle_delete(ctx):
    iid = ((ctx.body or {}).get("id", "")) or (ctx.query.get("id", [""])[0])
    items = [i for i in load_notes() if i["id"] != iid]
    save_notes(items)
    ctx.ok({"ok": True})


def routes():
    return {
        "/api/notes": handle_list,
        "/api/notes/add": handle_add,
        "/api/notes/update": handle_update,
        "/api/notes/delete": handle_delete,
    }
